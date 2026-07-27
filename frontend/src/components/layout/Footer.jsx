import { Mail } from "lucide-react";
import { GithubIcon, LinkedinIcon } from "./SocialIcons";
import { SITE_NAME, SOCIAL_LINKS, CREDITS } from "../../config";

export default function Footer() {
  return (
    <footer className="shrink-0 border-t border-slate-300 dark:border-slate-800 bg-white/70 dark:bg-slate-900/70 px-4 py-2 text-xs text-slate-500 flex flex-wrap items-center justify-between gap-2">
      <p>
        {SITE_NAME} é um projeto independente, inspirado no{" "}
        <a href={CREDITS.inspiredByUrl} target="_blank" rel="noreferrer" className="text-amber-600 dark:text-amber-400 hover:underline">
          {CREDITS.inspiredBy}
        </a>
        . Feito por Gabriel Lourenço.
      </p>
      <div className="flex items-center gap-3">
        <a href={SOCIAL_LINKS.github} target="_blank" rel="noreferrer" title="GitHub" className="hover:text-amber-500">
          <GithubIcon size={16} />
        </a>
        <a href={SOCIAL_LINKS.linkedin} target="_blank" rel="noreferrer" title="LinkedIn" className="hover:text-amber-500">
          <LinkedinIcon size={16} />
        </a>
        <a href={`mailto:${SOCIAL_LINKS.email}`} title={SOCIAL_LINKS.email} className="hover:text-amber-500">
          <Mail size={16} />
        </a>
      </div>
    </footer>
  );
}
