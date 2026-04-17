import { Component, OnInit, OnDestroy } from '@angular/core';
import { CommonModule } from '@angular/common';
import { ActivatedRoute, RouterModule } from '@angular/router';
import { PromptService, Prompt } from '../../services/prompt.service';
import { Subscription, timer } from 'rxjs';

@Component({
  selector: 'app-prompt-detail',
  standalone: true,
  imports: [CommonModule, RouterModule],
  templateUrl: './prompt-detail.component.html',
  styleUrls: ['./prompt-detail.component.css']
})
export class PromptDetailComponent implements OnInit, OnDestroy {
  prompt: Prompt | null = null;
  private pollingSub?: Subscription;

  constructor(
    private route: ActivatedRoute,
    private promptService: PromptService
  ) {}

  ngOnInit(): void {
    const id = this.route.snapshot.paramMap.get('id');
    if (id) {
      // Poll every 5 seconds for live view_count updates
      this.pollingSub = timer(0, 5000).subscribe(() => {
        this.promptService.getPrompt(id).subscribe({
          next: (data) => this.prompt = data,
          error: (err) => console.error('Error fetching prompt', err)
        });
      });
    }
  }

  ngOnDestroy(): void {
    if (this.pollingSub) {
      this.pollingSub.unsubscribe();
    }
  }
}
