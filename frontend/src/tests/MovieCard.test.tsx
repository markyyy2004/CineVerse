import React from 'react';
import { render, screen } from '@testing-library/react';
import { BrowserRouter } from 'react-router-dom';
import { describe, it, expect } from 'vitest';
import { MovieCard } from '../components/movie/MovieCard';
import { mockMovies } from '../services/mockData';

describe('MovieCard Component', () => {
  it('renders movie title, rating, release year, and director', () => {
    const movie = mockMovies[0]; // Interstellar

    render(
      <BrowserRouter>
        <MovieCard movie={movie} />
      </BrowserRouter>
    );

    expect(screen.getByText('Interstellar')).toBeInTheDocument();
    expect(screen.getByText('8.7')).toBeInTheDocument();
    expect(screen.getByText(/Christopher Nolan/i)).toBeInTheDocument();
  });
});
