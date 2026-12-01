import { Component } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { Router } from '@angular/router';
import { AuthService } from '../../services/auth.service';

@Component({
  selector: 'app-login',
  imports: [FormsModule],
  template: `
    <div class="login-box">
      <h2>Iniciar sesión</h2>

      <label for="usuario">Usuario</label>
      <input id="usuario" name="usuario" type="text" [(ngModel)]="usuario" />

      <label for="password">Contraseña</label>
      <input id="password" name="password" type="password" [(ngModel)]="clave" />

      <button id="btn-login" type="button" (click)="entrar()">Entrar</button>

      @if (error) {
        <p id="mensaje-error" class="error">{{ error }}</p>
      }
    </div>
  `,
  styles: `
    .login-box { max-width: 320px; margin: 80px auto; display: flex; flex-direction: column; gap: 8px; }
    .error { color: #c0392b; }
  `,
})
export class LoginComponent {
  usuario = '';
  clave = '';
  error = '';

  constructor(private auth: AuthService, private router: Router) {}

  entrar(): void {
    if (!this.usuario.trim() || !this.clave.trim()) {
      this.error = 'Debe completar usuario y contraseña';
      return;
    }
    if (this.auth.login(this.usuario, this.clave)) {
      this.error = '';
      this.router.navigate(['/productos']);
    } else {
      this.error = 'Usuario o contraseña incorrectos';
    }
  }
}