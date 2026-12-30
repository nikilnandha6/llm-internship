
import { Component } from '@angular/core';
import { ResumeService } from '../../services/resume';

@Component({
  selector: 'app-resume-upload',
  imports: [],
  templateUrl: './resume-upload.html',
  styleUrl: './resume-upload.css'
})
export class ResumeUpload {

  selectedFiles: File[] = [];
  message = '';
  uploading = false;

  constructor(private resumeService: ResumeService) {}

  onFilesSelected(event: Event) {

    const input = event.target as HTMLInputElement;

    if (!input.files) {
      return;
    }

    const files = Array.from(input.files);

    if (files.length > 5) {
      this.message = 'You can select a maximum of 5 resumes.';
      this.selectedFiles = [];
      input.value = '';
      return;
    }

    const validFiles = files.every(file =>
      file.name.toLowerCase().endsWith('.pdf') ||
      file.name.toLowerCase().endsWith('.docx')
    );

    if (!validFiles) {
      this.message = 'Only PDF and DOCX files are allowed.';
      this.selectedFiles = [];
      input.value = '';
      return;
    }

    this.selectedFiles = files;
    this.message = `${files.length} file(s) selected successfully.`;
  }

  uploadResumes() {

    if (this.selectedFiles.length === 0) {
      return;
    }

    this.uploading = true;
    this.message = 'Uploading resumes...';

    this.resumeService.uploadResumes(this.selectedFiles).subscribe({

      next: (response) => {
        this.message = response.message;
        this.selectedFiles = [];
        this.uploading = false;
      },

      error: (error) => {
        this.message = error.error?.detail || 'Resume upload failed.';
        this.uploading = false;
      }

    });
  }
}
