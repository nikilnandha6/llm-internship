import { Component } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { AuthService } from '../../services/auth.service';
import { Router } from '@angular/router';

@Component({
  selector: 'app-login',
  imports: [FormsModule],
  templateUrl: './login.html',
  styleUrl: './login.css'
})
export class Login {

  email = '';
  password = '';
  message = '';

  constructor(private authService: AuthService, private router: Router) {}

  onLogin() {

  this.authService.login(this.email, this.password)
    .subscribe({

      next: (response) => {
        console.log('Login successful:', response);
        this.router.navigate(['/chat']);
      },

      error: (error) => {
        console.error('Login error:', error);
        this.message = error.error?.detail || 'Login failed';
      }

    });

}
}