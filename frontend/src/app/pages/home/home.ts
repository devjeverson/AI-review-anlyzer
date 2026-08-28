import { Component, ViewChild} from '@angular/core';

import { ProductCard } from '../../components/product-card/product-card';
import { ReviewFormComponent } from '../../components/review-form/review-form';
import { SentimentSummary } from '../../components/sentiment-summary/sentiment-summary';
import { ReviewsList } from '../../components/reviews-list/reviews-list';

@Component({
  selector: 'app-home',
  standalone: true,
  imports: [
    ProductCard,
    ReviewFormComponent,
    SentimentSummary,
    ReviewsList
  ],
  templateUrl: './home.html',
  styleUrls: ['./home.scss']
})
export class Home {

  @ViewChild(SentimentSummary)
  analytics!: SentimentSummary;

  @ViewChild(ReviewsList)
  reviews!: ReviewsList;

  reloadData() {

    if (this.analytics) this.analytics.ngOnInit();
    if (this.reviews) this.reviews.loadReviews();

  }

}
