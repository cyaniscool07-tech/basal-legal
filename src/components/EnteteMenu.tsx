// Barre du haut en composants shadcn (refonte du 09/12). Les liens et libellés sont calculés par
// Entete.astro ; ce composant ne fait que l'affichage et l'interaction.
import { useEffect, useState } from 'react';
import { Globe, Menu, Moon, Sun } from 'lucide-react';
import { Button, buttonVariants } from '@/components/ui/button';
import {
  DropdownMenu, DropdownMenuContent, DropdownMenuItem, DropdownMenuTrigger,
} from '@/components/ui/dropdown-menu';
import { Sheet, SheetContent, SheetHeader, SheetTitle, SheetTrigger } from '@/components/ui/sheet';
import { cn } from '@/lib/utils';

type Lien = { href: string; nom: string; courant?: string };
type Langue = { code: string; nom: string; href: string; actif: boolean };

export default function EnteteMenu(props: {
  liens: Lien[]; langues: Langue[]; langueActuelle: string; t: { menu: string; langue: string; theme: string; dl: string; dlHref: string; ouvrir: string; fermer: string };
  menu: boolean;
}) {
  const { liens, langues, langueActuelle, t, menu } = props;
  const [sombre, setSombre] = useState(false);
  useEffect(() => setSombre(document.documentElement.dataset.theme === 'dark'), []);
  const basculer = () => {
    const d = document.documentElement;
    d.dataset.theme = d.dataset.theme === 'dark' ? 'light' : 'dark';
    try { localStorage.setItem('theme', d.dataset.theme); } catch {}
    setSombre(d.dataset.theme === 'dark');
  };

  return (
    <div className="ml-auto flex items-center gap-1.5">
      {menu && (
        <nav aria-label={t.menu} className="mr-2 hidden items-center gap-0.5 md:flex">
          {liens.map((l) => (
            <a key={l.href} href={l.href} aria-current={l.courant as any}
              className={cn(buttonVariants({ variant: 'ghost', size: 'lg' }), 'text-muted-foreground aria-[current]:bg-muted aria-[current]:text-foreground')}>
              {l.nom}
            </a>
          ))}
        </nav>
      )}
      <DropdownMenu>
        <DropdownMenuTrigger asChild>
          <Button variant="outline" className="h-11 gap-1.5 px-3 md:h-9" aria-label={`${t.langue} : ${langueActuelle}`}>
            <Globe /> <span aria-hidden className="text-xs font-semibold">{langueActuelle}</span>
          </Button>
        </DropdownMenuTrigger>
        <DropdownMenuContent align="end" className="min-w-44">
          {langues.map((l) => (
            <DropdownMenuItem key={l.code} asChild className="min-h-11 justify-between">
              <a href={l.href} hrefLang={l.code} lang={l.code} aria-current={l.actif ? 'true' : undefined}>
                <span className={l.actif ? 'font-semibold' : ''}>{l.nom}</span>
                <span className="text-xs text-muted-foreground">{l.code.toUpperCase()}</span>
              </a>
            </DropdownMenuItem>
          ))}
        </DropdownMenuContent>
      </DropdownMenu>
      <Button variant="outline" size="icon-lg" className="size-11 md:size-9" onClick={basculer} aria-label={t.theme}>
        {sombre ? <Sun /> : <Moon />}
      </Button>
      {menu && (
        <a href={t.dlHref} className={cn(buttonVariants({ size: 'lg' }), 'hidden h-9 px-4 sm:inline-flex')}>{t.dl}</a>
      )}
      {menu && (
        <Sheet>
          <SheetTrigger asChild>
            <Button variant="outline" size="icon-lg" className="size-11 md:hidden" aria-label={t.ouvrir}><Menu /></Button>
          </SheetTrigger>
          <SheetContent side="right" className="w-[85vw] max-w-sm" closeLabel={t.fermer}>
            <SheetHeader><SheetTitle>{t.menu}</SheetTitle></SheetHeader>
            <nav aria-label={t.menu} className="flex flex-col gap-1 px-4">
              {liens.map((l) => (
                <a key={l.href} href={l.href} aria-current={l.courant as any}
                  className="flex min-h-12 items-center rounded-lg px-3 text-base font-medium hover:bg-muted aria-[current]:bg-muted">
                  {l.nom}
                </a>
              ))}
              <a href={t.dlHref} className={cn(buttonVariants({ size: 'lg' }), 'mt-4 h-12 text-base')}>{t.dl}</a>
            </nav>
          </SheetContent>
        </Sheet>
      )}
    </div>
  );
}
