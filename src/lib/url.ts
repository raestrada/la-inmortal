export const SITE_ORIGIN = 'https://raestrada.github.io';

/** Base path without trailing slash, e.g. "" or "/la-inmortal". */
export const BASE = import.meta.env.BASE_URL.replace(/\/$/, '');

/** Prefix an internal path with the deployment base. */
export function withBase(path: string): string {
  if (!path) return BASE || '/';
  if (/^[a-z][a-z0-9+.-]*:/i.test(path) || path.startsWith('#')) return path;
  const clean = path.startsWith('/') ? path : `/${path}`;
  return `${BASE}${clean}`;
}

/** Absolute URL for canonical, OpenGraph and feeds. */
export function absoluteUrl(path: string): string {
  return new URL(withBase(path), SITE_ORIGIN).href;
}

export function stripBase(pathname: string): string {
  if (!BASE) return pathname;
  return pathname.startsWith(BASE) ? pathname.slice(BASE.length) || '/' : pathname;
}
