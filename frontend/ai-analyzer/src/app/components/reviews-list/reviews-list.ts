import { Component, OnInit } from '@angular/core';
import { ReviewService } from '../../services/review';

@Component({
  selector: 'app-reviews-list',
  standalone: true,
  templateUrl: './reviews-list.html',
  styleUrls: ['./reviews-list.scss']
})
export class ReviewsList implements OnInit {

  reviews:any[] = [];

  constructor(private reviewService: ReviewService){}

  ngOnInit(){

    this.reviewService.getReviews()
      .subscribe(data => this.reviews = data);

  }

}
