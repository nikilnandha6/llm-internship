
import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';

@Injectable({
  providedIn: 'root'
})
export class ResumeService {

  private apiUrl = 'http://localhost:8000';

  constructor(private http: HttpClient) {}

  uploadResumes(files: File[]): Observable<any> {

    const formData = new FormData();

    files.forEach(file => {
      formData.append('files', file);
    });

    return this.http.post(
      `${this.apiUrl}/upload-resumes`,
      formData,
      {
        withCredentials: true
      }
    );
  }
}
