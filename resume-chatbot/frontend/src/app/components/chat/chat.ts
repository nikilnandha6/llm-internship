import { Component } from '@angular/core';
import { Router } from '@angular/router';
import { AuthService } from '../../services/auth.service';

@Component({
  selector: 'app-chat',
  imports: [],
  templateUrl: './chat.html',
  styleUrl: './chat.css'
})
export class Chat {

  constructor(
    private authService: AuthService,
    private router: Router
  ) {}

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