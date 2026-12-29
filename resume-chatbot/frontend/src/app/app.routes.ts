import { Routes } from '@angular/router';
import { Chat } from './components/chat/chat';
import { Login } from './components/login/login';
import { Register } from './components/register/register';
import { authGuard } from './services/auth-guard';
import { guestGuard } from './services/guest-guard';


export const routes: Routes = [
  {
    path: '',
    redirectTo: 'login',
    pathMatch: 'full'
  },
  {
    path: 'login',
    component: Login,
    canActivate: [guestGuard]
  },
  {
    path: 'register',
    component: Register,
    canActivate: [guestGuard]
  },
  {
    path: 'chat',
    component: Chat,
    canActivate: [authGuard]
  }
];