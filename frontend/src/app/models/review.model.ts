export interface Review {
  id?: number;
  product_id?: string;
  review_text: string;
  rating: number;
  sentiment?: string;
  created_at?: string;
}

export interface SentimentSummary {
  positive: number;
  neutral: number;
  negative: number;
}

export interface AnalyticsResponse {
  average_rating: number;
  sentiment_summary: SentimentSummary;
  top_topics: string[];
  // compat flat
  positive: number;
  neutral: number;
  negative: number;
  topics: string[];
}