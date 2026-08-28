import { Component, Input, OnInit } from '@angular/core';
import { ReviewService } from '../../services/review';
import { CommonModule } from '@angular/common';

@Component({
  selector: 'app-sentiment-summary',
  standalone: true,
   imports: [CommonModule],
  templateUrl: './sentiment-summary.html',
  styleUrls: ['./sentiment-summary.scss']
 
})
  
export class SentimentSummary implements OnInit {

  @Input() analytics:any = {
    positive: 0,
    neutral: 0,
    negative: 0,
    average_rating: 0,
    topics: []
  };

  constructor(private reviewService: ReviewService){}

  ngOnInit(): void {

    this.reviewService.getAnalytics()
      .subscribe(data => this.analytics = data);

  }

}
