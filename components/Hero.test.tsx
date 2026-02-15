import { render, screen } from '@testing-library/react';
import { describe, it, expect, vi } from 'vitest';
import Hero from './Hero';
import React from 'react';

// Mock GitHubIcon to avoid issues with SVG imports if any
vi.mock('@/components/icons/GitHubIcon', () => ({
  default: () => <svg data-testid="github-icon" />,
}));

// Mock CodeExample as it might be complex or we want to focus on Hero
vi.mock('@/components/CodeExample', () => ({
  default: ({ code, href }: any) => (
    <div data-testid="code-example">
      <div data-testid="code-content">{code}</div>
      <a href={href} data-testid="github-link">GitHub Link</a>
    </div>
  ),
  HERO_AGENTS_MD: 'mocked agents md content',
}));

describe('Hero Component', () => {
  it('renders the main title', () => {
    render(<Hero />);
    const title = screen.getByText('AGENTS.md');
    expect(title).toBeInTheDocument();
  });

  it('renders the description', () => {
    render(<Hero />);
    expect(screen.getByText(/A simple, open format for guiding coding agents/i)).toBeInTheDocument();
    expect(screen.getByText(/Think of AGENTS.md as a/i)).toBeInTheDocument();
  });

  it('renders CTA buttons with correct links', () => {
    render(<Hero />);

    const exploreLink = screen.getByRole('link', { name: /explore examples/i });
    expect(exploreLink).toHaveAttribute('href', '#examples');

    const githubLink = screen.getByRole('link', { name: /view on github/i });
    expect(githubLink).toHaveAttribute('href', 'https://github.com/openai/agents.md');
  });

  it('renders the CodeExample component with correct props', () => {
    render(<Hero />);

    const codeExample = screen.getByTestId('code-example');
    expect(codeExample).toBeInTheDocument();

    const githubLinkInCode = screen.getByTestId('github-link');
    expect(githubLinkInCode).toHaveAttribute('href', 'https://github.com/openai/codex/blob/main/AGENTS.md');
  });
});
