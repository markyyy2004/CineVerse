import React from 'react';
import { Routes, Route } from 'react-router-dom';
import { HomePage } from '../pages/Home/HomePage';
import { LoginPage } from '../pages/Login/LoginPage';
import { RegisterPage } from '../pages/Register/RegisterPage';
import { ForgotPasswordPage } from '../pages/ForgotPassword/ForgotPasswordPage';
import { ResetPasswordPage } from '../pages/ResetPassword/ResetPasswordPage';
import { DashboardPage } from '../pages/Dashboard/DashboardPage';
import { MoviesPage } from '../pages/Movies/MoviesPage';
import { MovieDetailsPage } from '../pages/MovieDetails/MovieDetailsPage';
import { ActorDetailsPage } from '../pages/ActorDetails/ActorDetailsPage';
import { DirectorDetailsPage } from '../pages/DirectorDetails/DirectorDetailsPage';
import { ProfilePage } from '../pages/Profile/ProfilePage';
import { WatchlistPage } from '../pages/Watchlist/WatchlistPage';
import { CommunitiesPage } from '../pages/Communities/CommunitiesPage';
import { RecommendationsPage } from '../pages/Recommendations/RecommendationsPage';
import { SearchPage } from '../pages/Search/SearchPage';
import { AnalyticsPage } from '../pages/Analytics/AnalyticsPage';
import { SettingsPage } from '../pages/Settings/SettingsPage';
import { NotFoundPage } from '../pages/NotFound/NotFoundPage';
import { ProtectedRoute } from './ProtectedRoute';

import { AdminDashboardPage } from '../pages/Admin/AdminDashboardPage';

import { AdminMoviesPage } from '../pages/Admin/AdminMoviesPage';
import { AdminMovieEditorPage } from '../pages/Admin/AdminMovieEditorPage';
import { AdminUsersPage } from '../pages/Admin/AdminUsersPage';
import { AdminReviewsPage } from '../pages/Admin/AdminReviewsPage';
import { AdminAnalyticsPage } from '../pages/Admin/AdminAnalyticsPage';
import { AdminLogsPage } from '../pages/Admin/AdminLogsPage';

export const AppRoutes: React.FC = () => {
  return (
    <Routes>
      {/* Public Routes */}
      <Route path="/" element={<HomePage />} />
      <Route path="/login" element={<LoginPage />} />
      <Route path="/register" element={<RegisterPage />} />
      <Route path="/forgot-password" element={<ForgotPasswordPage />} />
      <Route path="/reset-password" element={<ResetPasswordPage />} />
      <Route path="/movies" element={<MoviesPage />} />
      <Route path="/movies/:id" element={<MovieDetailsPage />} />
      <Route path="/actors/:id" element={<ActorDetailsPage />} />
      <Route path="/directors/:id" element={<DirectorDetailsPage />} />
      <Route path="/search" element={<SearchPage />} />
      <Route path="/settings" element={<SettingsPage />} />

      {/* Protected Normal User Routes */}
      <Route
        path="/dashboard"
        element={
          <ProtectedRoute>
            <DashboardPage />
          </ProtectedRoute>
        }
      />
      <Route
        path="/watchlist"
        element={
          <ProtectedRoute>
            <WatchlistPage />
          </ProtectedRoute>
        }
      />
      <Route
        path="/profile"
        element={
          <ProtectedRoute>
            <ProfilePage />
          </ProtectedRoute>
        }
      />
      <Route
        path="/profile/:id"
        element={
          <ProtectedRoute>
            <ProfilePage />
          </ProtectedRoute>
        }
      />
      <Route
        path="/communities"
        element={
          <ProtectedRoute>
            <CommunitiesPage />
          </ProtectedRoute>
        }
      />
      <Route
        path="/recommendations"
        element={
          <ProtectedRoute>
            <RecommendationsPage />
          </ProtectedRoute>
        }
      />
      <Route
        path="/analytics"
        element={
          <ProtectedRoute>
            <AnalyticsPage />
          </ProtectedRoute>
        }
      />

      {/* Protected Admin Only Routes */}
      <Route
        path="/admin"
        element={
          <ProtectedRoute adminOnly>
            <AdminDashboardPage />
          </ProtectedRoute>
        }
      />
      <Route
        path="/admin/dashboard"
        element={
          <ProtectedRoute adminOnly>
            <AdminDashboardPage />
          </ProtectedRoute>
        }
      />
      <Route
        path="/admin/movies"
        element={
          <ProtectedRoute adminOnly>
            <AdminMoviesPage />
          </ProtectedRoute>
        }
      />
      <Route
        path="/admin/movies/new"
        element={
          <ProtectedRoute adminOnly>
            <AdminMovieEditorPage />
          </ProtectedRoute>
        }
      />
      <Route
        path="/admin/movies/:id/edit"
        element={
          <ProtectedRoute adminOnly>
            <AdminMovieEditorPage />
          </ProtectedRoute>
        }
      />
      <Route
        path="/admin/users"
        element={
          <ProtectedRoute adminOnly>
            <AdminUsersPage />
          </ProtectedRoute>
        }
      />
      <Route
        path="/admin/reviews"
        element={
          <ProtectedRoute adminOnly>
            <AdminReviewsPage />
          </ProtectedRoute>
        }
      />
      <Route
        path="/admin/analytics"
        element={
          <ProtectedRoute adminOnly>
            <AdminAnalyticsPage />
          </ProtectedRoute>
        }
      />
      <Route
        path="/admin/logs"
        element={
          <ProtectedRoute adminOnly>
            <AdminLogsPage />
          </ProtectedRoute>
        }
      />

      {/* 404 Route */}
      <Route path="*" element={<NotFoundPage />} />
    </Routes>
  );
};

