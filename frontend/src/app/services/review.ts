import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';
import { environment } from '../../environments/environment';
import { Review, AnalyticsResponse } from '../models/review.model';

export interface ReviewRequest {
  review_text: string;
  rating: number;
  product_id?: string;
}

@Injectable({
  providedIn: 'root'
})
export class ReviewService {
  private api = environment.apiUrl;

  constructor(private http: HttpClient) {}

  submitReview(review: ReviewRequest): Observable<Review> {
    return this.http.post<Review>(`${this.api}/reviews`, review);
  }

  getReviews(): Observable<Review[]> {
    return this.http.get<Review[]>(`${this.api}/reviews`);
  }

  getAnalytics(): Observable<AnalyticsResponse> {
    return this.http.get<AnalyticsResponse>(`${this.api}/analytics`);
  }
}