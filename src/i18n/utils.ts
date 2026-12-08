import { defaultLang, ui, type Lang, type UIKey } from './ui';
import { stripBase } from '@/lib/url';

export function getLangFromUrl(url: URL): Lang {
  const path = stripBase(url.pathname);
  const [, maybeLang] = path.split('/');
  if (maybeLang in ui) return maybeLang as Lang;
  return defaultLang;
}

export function useTranslations(lang: Lang) {
  return (key: UIKey): string => ui[lang]?.[key] ?? ui[defaultLang][key];
}

export function localePath(path: string, lang: Lang): string {
  return lang === defaultLang ? path : `/${lang}${path}`;
}
