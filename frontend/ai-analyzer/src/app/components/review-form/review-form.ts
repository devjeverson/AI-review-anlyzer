import { Component, EventEmitter, Output } from '@angular/core';
import { FormsModule } from '@angular/forms';

import { RatingStars } from '../rating-stars/rating-stars';
import { ReviewService } from '../../services/review';

@Component({
  selector: 'app-review-form',
  standalone: true,
  imports: [FormsModule, RatingStars],
  templateUrl: './review-form.html',
  styleUrls: ['./review-form.scss']
})
export class ReviewFormComponent {
  reviewText = '';
  rating = 0;
  loading = false;

  @Output()
  reviewSubmitted = new EventEmitter<void>();

  constructor(private reviewService: ReviewService) {}

  submit(): void {
    if (!this.reviewText || this.rating === 0) {
      alert('Please write a review and select a rating.');
      return;
    }

    this.loading = true;

    const payload = {
      review_text: this.reviewText,
      rating: this.rating
    };

    this.reviewService.submitReview(payload).subscribe({
      next: () => {
        this.reviewText = '';
        this.rating = 0;
        this.reviewSubmitted.emit();
        this.loading = false;
      },
      error: () => {
        alert('Error sending review');
        this.loading = false;
      }
    });
  }
}