
import { Component, ChangeDetectorRef } from '@angular/core';
import { Router } from '@angular/router';
import { FormsModule } from '@angular/forms';

import { AuthService } from '../../services/auth.service';
import { ChatService } from '../../services/chat';

@Component({
  selector: 'app-chat',
  imports: [FormsModule],
  templateUrl: './chat.html',
  styleUrl: './chat.css'
})

export class Chat {

  question = '';

  messages: { sender: string; text: string }[] = [];

  loading = false;

  constructor(
    private authService: AuthService,
    private chatService: ChatService,
    private router: Router,
    private cdr: ChangeDetectorRef
  ) {}

  sendMessage() {

    // Prevent empty messages or multiple simultaneous requests
    if (!this.question.trim() || this.loading) {
      return;
    }

    // Store the question before clearing the input
    const userQuestion = this.question.trim();

    // Display user's message
    this.messages.push({
      sender: 'user',
      text: userQuestion
    });

    this.question = '';
    this.loading = true;

    // Send question to FastAPI
    this.chatService.sendMessage(userQuestion).subscribe({

      next: (response) => {

        console.log('Backend response:', response);

        this.messages.push({
          sender: 'bot',
          text: response.answer
        });

        this.loading = false;

        this.cdr.detectChanges();
      },

      error: (error) => {

        console.error('Chat error:', error);

        this.messages.push({
          sender: 'bot',
          text: error.error?.detail || 'Something went wrong.'
        });

        this.loading = false;
        this.cdr.detectChanges();
      }

    });
  }

  onLogout() {

    this.authService.logout().subscribe({

      next: () => {
        this.router.navigate(['/login']);
      },

      error: (error) => {
        console.error('Logout failed:', error);
      }

    });

  }

}
