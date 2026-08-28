import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';

export interface ReviewRequest {
  review_text: string;
  rating: number;
}

export interface SumaryResponse {
  positive: number;
  neutral: number;
  negative: number;
  average_rating: number;
  topics: string[];
}



@Injectable({
  providedIn: 'root'
})
export class ReviewService {

  private api = 'http://localhost:8000';

  constructor(private http: HttpClient) {}

  submitReview(review: ReviewRequest): Observable<any>{
    return this.http.post<SumaryResponse>(`${this.api}/reviews`, review);
  }

  getAnalytics(): Observable<any>{
    return this.http.get(`${this.api}/analytics`);
  }

  getReviews(): Observable<any>{
    return this.http.get(`${this.api}/reviews`);
  }

  getSumary(): Observable<SumaryResponse>{
    return this.http.get<SumaryResponse>(`${this.api}/analytics`);
  }


}