import { Component, Input } from '@angular/core';
import { Review } from '../../models/review.model';

@Component({
  selector: 'app-reviews-list',
  standalone: true,
  imports: [],
  templateUrl: './reviews-list.html',
  styleUrls: ['./reviews-list.scss']
})
export class ReviewsList {
  @Input({ required: true }) reviews: Review[] | null = null;
}
