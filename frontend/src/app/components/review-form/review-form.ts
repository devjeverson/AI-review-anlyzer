import { Component, EventEmitter, Output } from '@angular/core';
import { ReactiveFormsModule, FormControl, FormGroup, Validators } from '@angular/forms';
import { CommonModule } from '@angular/common';
import { RatingStars } from '../rating-stars/rating-stars';
import { ReviewService } from '../../services/review';

@Component({
  selector: 'app-review-form',
  standalone: true,
  imports: [CommonModule, ReactiveFormsModule, RatingStars],
  templateUrl: './review-form.html',
  styleUrls: ['./review-form.scss']
})
export class ReviewFormComponent {
  loading = false;
  errorMessage = '';

  form = new FormGroup({
    review_text: new FormControl('', {
      nonNullable: true,
      validators: [Validators.required, Validators.minLength(10), Validators.maxLength(500)]
    }),
    rating: new FormControl<number>(0, {
      nonNullable: true,
      validators: [Validators.required, Validators.min(1), Validators.max(5)]
    })
  });

  @Output()
  reviewSubmitted = new EventEmitter<void>();

  constructor(private reviewService: ReviewService) {}

  get reviewTextControl() {
    return this.form.controls.review_text;
  }

  get ratingControl() {
    return this.form.controls.rating;
  }

  onRatingChange(value: number): void {
    this.ratingControl.setValue(value);
    this.ratingControl.markAsTouched();
  }

  submit(): void {
    this.errorMessage = '';
    if (this.form.invalid) {
      this.form.markAllAsTouched();
      return;
    }

    this.loading = true;
    const payload = this.form.getRawValue();

    this.reviewService.submitReview(payload).subscribe({
      next: () => {
        this.form.reset({ review_text: '', rating: 0 });
        this.reviewSubmitted.emit();
        this.loading = false;
      },
      error: (err) => {
        this.errorMessage = err?.error?.detail || 'Error sending review';
        this.loading = false;
      }
    });
  }
}