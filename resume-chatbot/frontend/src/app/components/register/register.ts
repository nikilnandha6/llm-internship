import { Component } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { AuthService } from '../../services/auth.service';
import { Router } from '@angular/router';

@Component({
  selector: 'app-register',
  imports: [FormsModule],
  templateUrl: './register.html',
  styleUrl: './register.css'
})
export class Register {

  email = '';
  password = '';
  confirmPassword = '';
  message = '';

  constructor(private authService: AuthService, private router: Router) {}

  onRegister() {

    if (this.password !== this.confirmPassword) {
      this.message = 'Passwords do not match!';
      return;
    }

    this.authService.register(this.email, this.password)
      .subscribe({

        next: (response) => {
          this.router.navigate(['/login']);
        },

        error: (error) => {
          this.message = error.error?.detail || 'Registration failed';
        }

      });

  }
}