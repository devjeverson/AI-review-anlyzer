import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';

@Injectable({
  providedIn: 'root'
})
export class ReviewService {

  private api = 'http://localhost:8000';

  constructor(private http: HttpClient) {}

  submitReview(review:any): Observable<any>{
    return this.http.post(`${this.api}/reviews`, review);
  }

  getAnalytics(): Observable<any>{
    return this.http.get(`${this.api}/analytics`);
  }

  getReviews(): Observable<any>{
    return this.http.get(`${this.api}/reviews`);
  }

}