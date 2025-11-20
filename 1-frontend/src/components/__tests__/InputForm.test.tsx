import { describe, it, expect, vi } from 'vitest';
import { render, screen, fireEvent, waitFor } from '@testing-library/react';
import { InputForm } from '../InputForm';

describe('InputForm', () => {
  it('renders all input fields', () => {
    const mockSubmit = vi.fn();
    render(<InputForm onSubmit={mockSubmit} />);

    expect(screen.getByLabelText(/attendance percentage/i)).toBeInTheDocument();
    expect(screen.getByLabelText(/weekly self-study hours/i)).toBeInTheDocument();
    expect(screen.getByLabelText(/total score/i)).toBeInTheDocument();
    expect(screen.getByLabelText(/class participation/i)).toBeInTheDocument();
  });

  it('validates attendance range', async () => {
    const mockSubmit = vi.fn();
    render(<InputForm onSubmit={mockSubmit} />);

    const attendanceInput = screen.getByLabelText(/attendance percentage/i);
    fireEvent.change(attendanceInput, { target: { value: '150' } });

    const submitButton = screen.getByRole('button', { name: /predict/i });
    fireEvent.click(submitButton);

    await waitFor(() => {
      expect(screen.getByText(/must be between 0 and 100/i)).toBeInTheDocument();
    });

    expect(mockSubmit).not.toHaveBeenCalled();
  });

  it('validates study hours range', async () => {
    const mockSubmit = vi.fn();
    render(<InputForm onSubmit={mockSubmit} />);

    const studyHoursInput = screen.getByLabelText(/weekly self-study hours/i);
    fireEvent.change(studyHoursInput, { target: { value: '50' } });

    const submitButton = screen.getByRole('button', { name: /predict/i });
    fireEvent.click(submitButton);

    await waitFor(() => {
      expect(screen.getByText(/must be between 0 and 40/i)).toBeInTheDocument();
    });

    expect(mockSubmit).not.toHaveBeenCalled();
  });

  it('submits valid form data', async () => {
    const mockSubmit = vi.fn();
    render(<InputForm onSubmit={mockSubmit} />);

    const attendanceInput = screen.getByLabelText(/attendance percentage/i);
    const studyHoursInput = screen.getByLabelText(/weekly self-study hours/i);
    const totalScoreInput = screen.getByLabelText(/total score/i);
    const participationInput = screen.getByLabelText(/class participation/i);

    fireEvent.change(attendanceInput, { target: { value: '75.5' } });
    fireEvent.change(studyHoursInput, { target: { value: '12.0' } });
    fireEvent.change(totalScoreInput, { target: { value: '70.0' } });
    fireEvent.change(participationInput, { target: { value: '7.0' } });

    const submitButton = screen.getByRole('button', { name: /predict/i });
    fireEvent.click(submitButton);

    await waitFor(() => {
      expect(mockSubmit).toHaveBeenCalledWith({
        attendance_percentage: 75.5,
        weekly_self_study_hours: 12.0,
        total_score: 70.0,
        class_participation: 7.0,
      });
    });
  });

  it('shows loading state when isLoading is true', () => {
    const mockSubmit = vi.fn();
    render(<InputForm onSubmit={mockSubmit} isLoading={true} />);

    const submitButton = screen.getByRole('button');
    expect(submitButton).toBeDisabled();
    expect(screen.getByText(/predicting/i)).toBeInTheDocument();
  });

  it('uses initial values when provided', () => {
    const mockSubmit = vi.fn();
    const initialValues = {
      attendance_percentage: 90.0,
      weekly_self_study_hours: 20.0,
      total_score: 85.0,
      class_participation: 8.5,
    };

    render(<InputForm onSubmit={mockSubmit} initialValues={initialValues} />);

    expect(screen.getByLabelText(/attendance percentage/i)).toHaveValue(90);
    expect(screen.getByLabelText(/weekly self-study hours/i)).toHaveValue(20);
    expect(screen.getByLabelText(/total score/i)).toHaveValue(85);
    expect(screen.getByLabelText(/class participation/i)).toHaveValue(8.5);
  });
});
