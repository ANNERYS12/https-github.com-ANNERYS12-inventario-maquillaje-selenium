import { Component, inject, signal } from '@angular/core';
import { RouterOutlet, RouterLink } from '@angular/router';
import { PerfilMenuComponent } from './components/perfil-menu/perfil-menu.component';
import { AuthService } from './services/auth.service';

@Component({
  imports: [RouterOutlet, RouterLink, PerfilMenuComponent],
  selector: 'app-root',
  styleUrl: './app.css',
  templateUrl: './app.html',
})
export class App {
  protected readonly title = signal('app-temp');
  protected readonly auth = inject(AuthService);
}