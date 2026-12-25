import { Component, type PropsWithChildren, type ReactNode } from "react";

interface Props {
  fallback?: ReactNode;
  /** Prepares a second attempt, such as clearing a failed download. */
  retry?: () => void;
  /** Passes the error on instead of showing the fallback. */
  required?: boolean;
}

interface State {
  failure: { error: unknown } | null;
  retried: boolean;
}

export class ErrorBoundary extends Component<PropsWithChildren<Props>, State> {
  state: State = { failure: null, retried: false };

  static getDerivedStateFromError(error: unknown) {
    return { failure: { error } };
  }

  componentDidCatch() {
    const { retry } = this.props;
    if (!retry || this.state.retried) return;
    retry();
    this.setState({ failure: null, retried: true });
  }

  render() {
    const { children, fallback = null, retry, required } = this.props;
    const { failure, retried } = this.state;
    if (!failure) return children;
    if (required && (retried || !retry)) throw failure.error;
    return fallback;
  }
}
