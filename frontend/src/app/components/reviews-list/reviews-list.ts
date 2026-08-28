import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { ReviewService } from '../../services/review';

@Component({
  selector: 'app-reviews-list',
  standalone: true,
  imports: [CommonModule],
  templateUrl: './reviews-list.html',
  styleUrls: ['./reviews-list.scss']
})
export class ReviewsList implements OnInit {

  reviews:any[] = [];

  constructor(private reviewService: ReviewService){}

  ngOnInit(){
    this.loadReviews();
  }

  loadReviews() {

    this.reviewService.getReviews()
      .subscribe(data => this.reviews = data);

  }

}
