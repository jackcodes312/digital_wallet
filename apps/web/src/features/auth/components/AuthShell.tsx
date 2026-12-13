import type { ReactNode } from "react";

export function AuthShell({ children }: { children: ReactNode }) {
  return (
    <main>
      <h1>Digital Wallet</h1>
      {children}
    </main>
  );
}