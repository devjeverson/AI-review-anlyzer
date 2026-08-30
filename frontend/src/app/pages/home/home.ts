import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { forkJoin } from 'rxjs';
import { ProductCard } from '../../components/product-card/product-card';
import { ReviewFormComponent } from '../../components/review-form/review-form';
import { SentimentSummary } from '../../components/sentiment-summary/sentiment-summary';
import { ReviewsList } from '../../components/reviews-list/reviews-list';
import { ReviewService } from '../../services/review';
import { Review, AnalyticsResponse } from '../../models/review.model';

@Component({
  selector: 'app-home',
  standalone: true,
  imports: [CommonModule, ProductCard, ReviewFormComponent, SentimentSummary, ReviewsList],
  templateUrl: './home.html',
  styleUrls: ['./home.scss']
})
export class Home implements OnInit {
  analytics: AnalyticsResponse | null = null;
  reviews: Review[] | null = null;
  loading = true;
  error = '';

  constructor(private reviewService: ReviewService) {}

  ngOnInit(): void {
    this.loadData();
  }

  loadData(): void {
    this.loading = true;
    this.error = '';
    forkJoin({
      analytics: this.reviewService.getAnalytics(),
      reviews: this.reviewService.getReviews()
    }).subscribe({
      next: ({ analytics, reviews }) => {
        this.analytics = analytics;
        this.reviews = reviews;
        this.loading = false;
      },
      error: () => {
        this.error = 'Failed to load data';
        this.loading = false;
      }
    });
  }

  reloadData(): void {
    this.loadData();
  }
}
