# Polices locales

Fichiers WOFF2 sans modification, récupérés le 24 décembre 2026 depuis
Google Fonts. Les sous-ensembles latin et latin étendu suivent les plages
Unicode de la feuille Google Fonts. Le latin couvre notamment les accents
français, les ligatures œ/Œ et le point médian de l’écriture inclusive.

- Inter v21 : [latin](https://fonts.gstatic.com/s/inter/v21/UcC73FwrK3iLTeHuS_nVMrMxCp50SjIa1ZL7.woff2),
  [latin étendu](https://fonts.gstatic.com/s/inter/v21/UcC73FwrK3iLTeHuS_nVMrMxCp50SjIa25L7SUc.woff2).
  Inter 4.001 est variable ; le site utilise les graisses 400 à 600.
  [Source et licence OFL](https://github.com/google/fonts/tree/main/ofl/inter) :
  [inter-OFL.txt](inter-OFL.txt).
- Poppins v24 : [latin](https://fonts.gstatic.com/s/poppins/v24/pxiByp8kv8JHgFVrLCz7Z1xlFQ.woff2),
  [latin étendu](https://fonts.gstatic.com/s/poppins/v24/pxiByp8kv8JHgFVrLCz7Z1JlFc-K.woff2).
  Poppins 4.004 est fourni en graisse 700.
  [Source et licence OFL](https://github.com/google/fonts/tree/main/ofl/poppins) :
  [poppins-OFL.txt](poppins-OFL.txt).

La feuille principale utilise `font-display: swap` et les polices de repli
existantes. Les sous-ensembles sont chargés selon les caractères affichés.
Aucun préchargement n’est imposé : les polices sont découvertes dans la
feuille principale, sans connexion à un domaine tiers.
