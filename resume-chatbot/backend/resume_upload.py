
import os
import uuid
import zipfile
from io import BytesIO

from fastapi import APIRouter, UploadFile, File, HTTPException, Depends
from database import get_connection
from auth.dependencies import get_current_user

router = APIRouter()

UPLOAD_DIR = "uploads"
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10 MB

os.makedirs(UPLOAD_DIR, exist_ok=True)


def validate_file(filename, content):

    extension = os.path.splitext(filename)[1].lower()

    if extension not in {".pdf", ".docx"}:
        raise HTTPException(
            status_code=400,
            detail="Only PDF and DOCX files are allowed"
        )

    if not content:
        raise HTTPException(
            status_code=400,
            detail="Empty files are not allowed"
        )

    if len(content) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=400,
            detail="Each file must be 10 MB or smaller"
        )

    # Check actual PDF content
    if extension == ".pdf" and not content.startswith(b"%PDF-"):
        raise HTTPException(
            status_code=400,
            detail="Invalid PDF file"
        )

    # Check actual DOCX content
    if extension == ".docx":
        try:
            with zipfile.ZipFile(BytesIO(content)) as docx:
                if (
                    "[Content_Types].xml" not in docx.namelist()
                    or "word/document.xml" not in docx.namelist()
                ):
                    raise ValueError("Invalid DOCX structure")
        except Exception:
            raise HTTPException(
                status_code=400,
                detail="Invalid DOCX file"
            )


@router.post("/upload-resumes")
def upload_resumes(
    files: list[UploadFile] = File(...),
    user_id: int = Depends(get_current_user)
):

    if not files:
        raise HTTPException(
            status_code=400,
            detail="No files selected"
        )

    if len(files) > 5:
        raise HTTPException(
            status_code=400,
            detail="Maximum 5 resumes allowed"
        )

    prepared_files = []

    # Validate every file before saving anything
    for file in files:
        content = file.file.read()
        filename = file.filename or "resume"

        validate_file(filename, content)

        prepared_files.append((filename, content))

    connection = get_connection()
    cursor = None
    saved_paths = []

    try:
        cursor = connection.cursor()

        # Lock the user's database row to protect the 5-file limit
        cursor.execute(
            "SELECT user_id FROM users WHERE user_id = %s FOR UPDATE",
            (user_id,)
        )

        if cursor.fetchone() is None:
            raise HTTPException(
                status_code=403,
                detail="User account unavailable"
            )

        cursor.execute(
            "SELECT COUNT(*) FROM resumes WHERE user_id = %s",
            (user_id,)
        )

        existing_count = cursor.fetchone()[0]

        if existing_count + len(prepared_files) > 5:
            raise HTTPException(
                status_code=400,
                detail="Maximum 5 resumes allowed per user"
            )

        user_folder = os.path.join(UPLOAD_DIR, str(user_id))
        os.makedirs(user_folder, exist_ok=True)

        uploaded_names = []

        for original_name, content in prepared_files:

            extension = os.path.splitext(original_name)[1].lower()
            stored_name = f"{uuid.uuid4()}{extension}"

            file_path = os.path.join(user_folder, stored_name)

            with open(file_path, "wb") as output:
                output.write(content)

            saved_paths.append(file_path)

            cursor.execute(
                """
                INSERT INTO resumes (user_id, filename, file_path)
                VALUES (%s, %s, %s)
                """,
                (user_id, original_name, file_path)
            )

            uploaded_names.append(original_name)

        connection.commit()

        return {
            "message": "Resumes uploaded successfully",
            "uploaded_files": uploaded_names
        }

    except Exception:
        connection.rollback()

        # Remove files created by this failed upload
        for path in saved_paths:
            if os.path.exists(path):
                os.remove(path)

        raise

    finally:
        if cursor:
            cursor.close()

        connection.close()
