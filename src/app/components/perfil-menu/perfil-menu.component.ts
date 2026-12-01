import { Component } from '@angular/core';
import { Router } from '@angular/router';
import { AuthService } from '../../services/auth.service';

@Component({
  selector: 'app-perfil-menu',
  template: `
    @if (auth.estaLogueado()) {
      <div class="perfil">
        <button id="icono-perfil" type="button" class="icono" aria-label="Perfil">
          <svg width="32" height="32" viewBox="0 0 24 24" fill="currentColor">
            <circle cx="12" cy="8" r="4" />
            <path d="M4 21c0-4.4 3.6-7 8-7s8 2.6 8 7z" />
          </svg>
        </button>

        <div class="menu">
          <button id="btn-cerrar-sesion" type="button" (click)="cerrarSesion()">
            Cerrar sesión
          </button>
        </div>
      </div>
    }
  `,
  styles: `
    .perfil { position: fixed; top: 12px; right: 20px; z-index: 1000; }
    .icono { background: none; border: none; cursor: pointer; color: #333; padding: 4px; }
    .menu {
      display: none; position: absolute; right: 0; top: 100%;
      background: #fff; border: 1px solid #ddd; border-radius: 6px;
      box-shadow: 0 4px 10px rgba(0,0,0,.15); min-width: 150px;
    }
    .perfil:hover .menu { display: block; }
    .menu button {
      width: 100%; padding: 10px 14px; border: none; background: none;
      text-align: left; cursor: pointer; font-size: 14px;
    }
    .menu button:hover { background: #f3f3f3; color: #000; }
  `,
})
export class PerfilMenuComponent {
  constructor(public auth: AuthService, private router: Router) {}

  cerrarSesion(): void {
    this.auth.logout();
    this.router.navigate(['/login']);
  }
}