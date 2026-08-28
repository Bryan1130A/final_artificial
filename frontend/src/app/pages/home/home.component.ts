import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';
import { RouterLink } from '@angular/router';
import { CatalogService, Product } from '../../core/catalog.service';
import { ChatUiService } from '../../core/chat-ui.service';
import { productImageFor } from '../../core/product-images';
import { ProductCardComponent } from '../../shared/product-card/product-card.component';

@Component({
  selector: 'app-home',
  standalone: true,
  imports: [CommonModule, RouterLink, ProductCardComponent],
  templateUrl: './home.component.html',
  styleUrl: './home.component.css'
})
export class HomeComponent {
  get featured(): Product[] {
    return this.catalog.products().slice(0, 12);
  }

  get recommended(): Product[] {
    return this.catalog.products().slice(12, 18);
  }

  constructor(private catalog: CatalogService, public chatUi: ChatUiService) {}

  productImage(category: string): string | null {
    return productImageFor(category);
  }

  get mockupThumbs(): string[] {
    return ['headphone', 'watch', 'camera']
      .map(category => productImageFor(category))
      .filter((url): url is string => !!url);
  }
}
