import { Component, Input } from '@angular/core';
import { AnalyticsResponse } from '../../models/review.model';

@Component({
  selector: 'app-sentiment-summary',
  standalone: true,
  imports: [],
  templateUrl: './sentiment-summary.html',
  styleUrls: ['./sentiment-summary.scss']
})
export class SentimentSummary {
  @Input({ required: true }) analytics: AnalyticsResponse | null = null;
}
