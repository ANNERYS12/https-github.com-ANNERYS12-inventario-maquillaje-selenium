import { Routes } from '@angular/router';
import { LoginComponent } from './components/login/login.component';
import { RegistrarProductoComponent } from './components/registrar-producto/registrar-producto.component';
import { ListarProductosComponent } from './components/listar-productos/listar-productos.component';
import { EditarProductoComponent } from './components/editar-producto/editar-producto.component';
import { authGuard } from './guards/auth.guard';

export const routes: Routes = [
  { path: '', redirectTo: 'login', pathMatch: 'full' },
  { path: 'login', component: LoginComponent },
  { path: 'registrar', component: RegistrarProductoComponent, canActivate: [authGuard] },
  { path: 'productos', component: ListarProductosComponent, canActivate: [authGuard] },
  { path: 'editar/:id', component: EditarProductoComponent, canActivate: [authGuard] },
];