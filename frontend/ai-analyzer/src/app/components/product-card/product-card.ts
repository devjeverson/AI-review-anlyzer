import { Component } from '@angular/core';

@Component({
  selector: 'app-product-card',
  standalone: true,
  templateUrl: './product-card.html',
  styleUrls: ['./product-card.scss']
})
export class ProductCard {

  product = {
    name: 'SmartSpeaker X',
    description: 'High-quality smart speaker with AI assistant.',
    image: 'assets/speaker.png'
  };

}
