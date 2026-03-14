import { ComponentFixture, TestBed } from '@angular/core/testing';

import { SentimentSummary } from './sentiment-summary';

describe('SentimentSummary', () => {
  let component: SentimentSummary;
  let fixture: ComponentFixture<SentimentSummary>;

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [SentimentSummary]
    })
    .compileComponents();

    fixture = TestBed.createComponent(SentimentSummary);
    component = fixture.componentInstance;
    await fixture.whenStable();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
