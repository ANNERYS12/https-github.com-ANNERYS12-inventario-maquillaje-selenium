import { Injectable, signal } from '@angular/core';

@Injectable({ providedIn: 'root' })
export class AuthService {
  private readonly USUARIO = 'admin';
  private readonly CLAVE = '12345';
  private logueado = signal(this.leerSesion());

  private leerSesion(): boolean {
    return typeof sessionStorage !== 'undefined' && sessionStorage.getItem('sesion') === 'activa';
  }

  login(usuario: string, clave: string): boolean {
    const ok = usuario === this.USUARIO && clave === this.CLAVE;
    if (ok && typeof sessionStorage !== 'undefined') {
      sessionStorage.setItem('sesion', 'activa');
    }
    this.logueado.set(ok);
    return ok;
  }

  logout(): void {
    if (typeof sessionStorage !== 'undefined') {
      sessionStorage.removeItem('sesion');
    }
    this.logueado.set(false);
  }

  estaLogueado(): boolean {
    return this.logueado();
  }
}