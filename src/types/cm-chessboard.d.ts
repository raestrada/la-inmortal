declare module 'cm-chessboard' {
  export class Chessboard {
    constructor(context: HTMLElement, props?: Record<string, unknown>);
    setPosition(fen: string, animated?: boolean): Promise<void>;
    getPosition(): string;
    setOrientation(color: string, animated?: boolean): Promise<void>;
  }
  export const FEN: { start: string; empty: string };
  export const COLOR: { white: string; black: string };
  export const BORDER_TYPE: { none: string; thin: string; frame: string };
}
