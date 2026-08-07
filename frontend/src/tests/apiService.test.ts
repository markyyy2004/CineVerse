import { describe, it, expect } from 'vitest';
import { movieService } from '../services/movieService';
import { recommendationService } from '../services/recommendationService';

describe('API Services', () => {
  it('fetches list of movies with pagination', async () => {
    const res = await movieService.getMovies({ limit: 5 });
    expect(res.status).toBe('success');
    expect(res.data.length).toBeGreaterThan(0);
  });

  it('fetches movie recommendations for user', async () => {
    const res = await recommendationService.getMovieRecommendations('u1');
    expect(res.status).toBe('success');
    expect(res.data.length).toBeGreaterThan(0);
    expect(res.data[0].reason).toBeDefined();
  });
});
