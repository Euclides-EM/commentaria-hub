# Entries missing from `items_print.csv`

Sources checked:

1. **P. J. Wallis, *A Check List of British Euclids up to 1850*** (Newcastle, 1967), 17 pp. The PDF is a typescript scan with no text layer, so it was transcribed by eye. The data pages run 1570–1850, plus "later editions by earlier authors" for 1851–1887. An editor index is at the end.
2. **ListaTitulos.pdf**: a list of Spanish/Iberian Euclid editions, 1576–1803.

Scope, as agreed:

- **Every date is covered.** Missing entries up to 1750 are listed one by one. Missing entries after 1750 are condensed into one row per editor.
- **Only *Elements* entries count.** A Wallis entry counts only if its Contents column includes `E`. Data-only, Porisms-only, Exercises-only and Key-only entries are left out. Entries whose Contents column is blank are listed separately under [Contents not stated](#3-wallis-entries-with-no-contents-stated) so you can decide on them. Taylor's Proclus translation (1788/1792) is kept, because Wallis marks it `E`.
- **British-edited editions printed abroad or in translation are in scope.** These include Whiston at Amsterdam and Venice, Simson in German, Thompson in French at Paris, Potts at Hanover and Playfair at Calcutta.
- Items already in `items_print.csv` are not described. The matching keys are listed only as a compact audit trail.

---

## Wallis column key

| Column | Meaning |
|---|---|
| Date | Year of publication as Wallis gives it |
| # | The number Wallis prints before the language letter: Riccardi's sequence number within that year (e.g. `3L` in 1665 = Riccardi 1665.3). Blank means the item is not in Riccardi. |
| L | Language: E English, L Latin, K Greek, G German, F French |
| STC/Wing | STC number (to 1640) or Wing number (1641–1700) |
| BMW | Wallis, *Check List of British Mathematical Writers* (the editor's first-work year); `α` = anonymous |
| C | Contents: A Archimedes, D Data, E Elements, H History, K Key, L Logarithms, P Porisms, T Trigonometry, X Exercises, `+` Appendix |
| F | Format: 2 = folio, 4 = 4to, 8 = 8vo, 12 = 12mo, etc. |
| Pv | Place: L London, O Oxford, C Cambridge, E Edinburgh, G Glasgow, D Dublin, A Amsterdam, P Paris, V Venice, K Osnabrück, Y Canterbury, X St Andrews, B Bury St Edmunds, bC Coventry, W Wisbech. A trailing number is the number of volumes; `i`/`ii` = volume. |

Full editor names come from Wallis's index.

---

## 1. Wallis: missing entries, 1570–1750 (itemised)

| Date | # | L | Main editor | STC/Wing | BMW | C | F | Pv | Wallis notes / remarks |
|---|---|---|---|---|---|---|---|---|---|
| 1621 | 2 | L | Savile, Henry | STC 21782 | 621 | E | 4 | O | *Praelectiones tresdecim in principium Elementorum Euclidis* |
| 1645 | 3 | L | — (anon.) | | | E | 12 | O | **Suspect.** Wallis: "? early version of or mistake for 1654 (Fournier & Duhamel's *Elementa*)". The collection has London_1654, so this may be a Riccardi ghost rather than a real edition. |
| 1658 | 3 | L | White, Thomas | W1821 | 658 | E | 12 | L | Probably *Euclides metaphysicus*; to be verified |
| 1665 | 4 | L | Barrow, Isaac | — | 655 | E | 8 | C | Cambridge 1665 Latin Barrow. The collection has only Fournier for Cambridge 1665. |
| 1665 | 2 | L | Ryff, Peter | R2421 | 665 | E | 8 | O | *Quaestiones geometricae in Euclidis et P. Rami Stoicheiōsin*, Oxford reprint (see D4 on YYSO2D) |
| 1667 / 1693 / 1698 | | L | Oughtred, William | | 631 | E | 8 | O | *Clavis mathematica* editions named only in Wallis's notes to 1652 and 1662. None is in the collection. |
| 1677 | 3 | E | Moxon, Joseph | E3389 | 654 | E | 4 | L | "tr. from Dutch" |
| 1679 | 2 | L | Barrow, Isaac | E3394+ | 655 | E | 12 | L | |
| 1684 (recte 1682) | 2 | E | Ash, St George | — | 682 | E | | | Wallis: "recte 1682" |
| 1691 | 1 | L | Barrow, Isaac | — | 655 | E | 2 | L | Folio. Unusual for Barrow's Euclid, so possibly *Lectiones* or the Archimedes volume. |
| 1701 | | E | Alingham, William | — | 691 | E | 8 | L | Reissue of the 1700 *Epitome* (London_1700 in the collection) |
| 1701 | | E | Harris, John | — | 701 | ET | 12 | L | Translation of Pardies, *Elements of geometry* |
| 1702 | | E | Harris, John (2) | — | 701 | ET | 8 | L | Pardies |
| 1704 | | E | Hallifax, William (4) | — | 685 | E | 8 | O | Dechales |
| 1705 | | E | Harris, John (3) | — | 701 | ET | 8 | L | Pardies |
| 1705 | 6 | L | Thwaites, Edward | — | 705 | E | 8 | — | No place given |
| 1707 | | L | Berkeley, George | — | 707 | E | 8 | L | |
| 1707 | 1 | L | Hunt, Joseph | — | 707 | E | 8 | O | |
| 1707 | 2 | L | Hunt, Joseph | — | 707 | E | 8 | O | Mersenne |
| 1709 | 3 | L | Hudson, John | — | 709 | E | 2 | O | Commandino |
| 1710 | | L | Whiston, William (2) | — | 696 | AE | 8 | C | Tacquet |
| 1711 | | L | Barrow, Isaac | — | 655 | ADE | 12 | L | |
| 1711 | | E | Harris, John (4) | — | 701 | ET | 8 | L | Pardies |
| 1712 | | E | Hallifax, William (5) | — | 685 | E | 8 | L | Dechales |
| 1714 | | E | Alingham, William (2) | — | 691 | E | 8 | L | |
| 1714 | 1 | E | Whiston, William (3) | — | 696 | AE | 8 | L | Tacquet, first English Whiston |
| 1715 | 1 | L | Keill, John | — | 698 | ELT | 8 | O | Commandino |
| 1717 | | E | Harris, John (5) | — | 701 | ET | 12 | L | Pardies |
| 1719 | | ? | Whiston, William (4) | — | 696 | AE | 8 | L | Tacquet; language not given |
| 1720 | | E | Hallifax, William (6) | — | 685 | E | 8 | L | Dechales |
| 1720 | | E | Williams, Reeve | — | 685 | E | 12 | L | Dechales |
| 1722 | | L | Whiston, William (3) | — | 696 | AE | 8 | C | Tacquet |
| 1723 | 6 | E | Hodgson, James | — | 704 | E | 4 | L2 | *A System of the Mathematics* |
| 1723 | 2 | E | Keill, John | — | 698 | ELT | 8 | L | First English Keill (Cunn); Commandino |
| 1723 | 7 | L | Keill, John [3] | — | 698 | ELT | 8 | O | Commandino |
| 1725 | | E | Cunn, Samuel | — | 714 | E+ | 8 | L | Commandino |
| 1725 | | E | Harris, John (6) | — | 701 | ET | 8 | L | Pardies |
| 1725 | 1 | L | Whiston, William | — | 696 | AE | 8 | A | Tacquet; **Amsterdam** |
| 1726 | 2 | E | Hallifax, William (7) | — | 685 | E | 8 | L | Dechales |
| 1726 | | E | Williams, Reeve | — | 685 | E | 12 | L | Dechales |
| 1728 | | E | Cunn, Samuel | — | 714 | E+ | 8 | L | Commandino |
| 1728 | | E | Gregory, David | — | 684 | E | 8 | L | Edmund Stone's edition; "see 1731.1 & 3" |
| 1728 | | E | Keill, John (2) | — | 698 | ELT | 8 | L | Cunn; Commandino |
| 1728 | 2 | E | Whiston, William (6) | — | 696 | AE+ | 8 | D | Tacquet, Fuller; **Dublin** |
| 1731 | 3 | E | Gregory, David | — | 684 | E | | | Wallis: "? recte 1728" |
| 1731 | 1 | E | Gregory, David | — | 684 | DEH | 8 | L ii | Stone; completes the 1728 volume |
| 1731 | 4 | L | Keill, John [4] | — | 698 | ELT | 8 | O | |
| 1733 | 1 | E | Keill, John (3) | — | 698 | ELT+ | 8 | L | Cunn, Ham; "? same as 1733.2" |
| 1734 | | E | Harris, John (7) | — | 701 | ET | 8 | L | Pardies |
| 1734 | | E | Harris, John (9) | — | 701 | ET | 8 | D | Pardies; **Dublin** |
| 1737 | 4 | L | Whiston, William | — | 696 | AET | 8 | V | Tacquet; **Venice** |
| 1739 | | E | Martin, Benjamin | — | 735 | E | 8 | L | |
| 1741 | | E | Keill, John (4) | — | 698 | ELT | 8 | L | Commandino, Cunn |
| 1744 | 1 | L | Whiston, William | — | 696 | AET | 8 | N2 | Place code "N" is not in Wallis's key; 2 vols |
| 1745 | | E | Gregory, David | — | 684 | EH | 8 | E | Maclaurin, *Practical geometry*. The collection has only the 1761 and 1787 editions. |
| 1745 | 2 | E | Keill, John (5) | — | 698 | ELT | 8 | L | Commandino, Cunn |
| 1746 | | E | Harris, John (8) | — | 701 | ET | 8 | L | Pardies |
| 1747 | 2 | L | Keill, John [5] | — | 698 | ELT | 8 | O | Commandino |
| 1747 | 1 | E | Whiston, William (6) | — | 696 | AE | 8 | L | Tacquet |
| 1748 | | E | Hallifax, William | — | 685 | E | | | Dechales |
| 1748 | 2 | E | Williams, Reeve (5) | — | 685 | E | 12 | L | Ashby, Dechales |
| 1749 | 2 | E | Keill, John (6) | — | 698 | DELT | 8 | L | Commandino, Cunn |

**Up to 1750: 62 missing rows.** Wallis's Barrow 1688 is not counted; see D1. The Oughtred row covers three *Clavis* editions.

Whole series with nothing in the collection:

- Harris/Pardies: 9 editions, 1701–1746.
- Hallifax/Dechales: 1704–1748, after the 1700 edition we hold.
- Keill in English: 1723 onward.
- Whiston/Tacquet after the 1703 and 1727 editions we hold.
- Cunn.

---

## 2. Wallis: missing entries after 1750 (condensed by editor)

These are the dates of every *Elements* entry that is missing from the collection. Place is London unless marked: E = Edinburgh, G = Glasgow, D = Dublin, O = Oxford, C = Cambridge, X = St Andrews, B = Bury St Edmunds, bC = Coventry, W = Wisbech. `?` marks a date that Wallis himself queries. Entries after 1850 come from Wallis's "later editions by earlier authors" section.

| Editor (base work, BMW) | Missing dates |
|---|---|
| **Simson, Robert** (723) | 1757; 1762 G; 1765 E (?recte 1767); 1767 E; 1771 E; 1772 E; 1775 E; 1781 E; 1781 G; 1787 E; 1791 E; 1793 E; 1795 D; 1799 E; 1799 (German); 1801; 1803 D; 1803 G; 1803 E (Wright); 1804; 1806; 1809 (×2, possibly the same); 1810 D (Wright, Lynch); 1811; 1812 E (Christison); 1814 E; 1816 E; 1817 G (Christison); 1818; 1820 (Robertson); 1822; 1823 E (Christison); 1824 (Adams); 1825 (Adams); 1827; 1830 (Robertson); 1832 (12mo); 1834 (Robertson); 1836 E (Davidson); 1838 O (Robertson); 1839 (16mo, Maynard); 1841 (Maynard); 1844 (Maynard); 1851 (Maynard); 1852 (Maynard); 1853 (Hose); 1853; 1859 (Maynard); 1860 |
| **Keill, John** (698) | 1752; 1754; 1759; 1762; 1765; 1772; 1775 E; 1782; 1799 |
| **Whiston, William / Tacquet** (696) | 1753 D (Fuller); 1772 D; 1784 (place "N"); 1785 D (?recte 1795); 1795 D (Latin) |
| **Gregory, David / Maclaurin / Stone** (684) | 1751 E; 1752 (Stone); 1763; 1766 E; 1769 E; 1780 E; 1796 E; 1802 O (Stone) |
| **Williams, Reeve / Dechales** (685) | 1756 |
| **Cowley, John Lodge** (752) | 1758; 1759 |
| — anon., *Theoremata … ex Euclidis Elementis* (761α) | 1761 D (Latin) |
| **Emerson, William** (736) | 1763; 1794 |
| **Payne, William** (767) | 1767 (*Introduction*) |
| **Fenn, Joseph** (769) | 1769 D (vol. ii 1772) |
| **Douglas, George** (776) | 1776 E; 1780 E; 1812 E |
| **Austin, William** (781) | 1781 O |
| **Williamson, James** (780) | 1781 O (vol. i); 1788 O (vol. ii) |
| **Scott, William** (771) | 1782 E (12mo) |
| **Ludlam, William** (769), *Rudiments* | 1785 C; 1787; 1790; 1794; 1809 (Fryer) |
| **Davy, Charles** (787), *Letters* | 1787 B (2 vols) |
| **Taylor, Thomas** (780), Proclus commentary (marked E by Wallis) | 1788 (vol. i; vol. ii 1789); 1792 (2 vols) |
| **Elrington, Thomas** (788) | 1789 D; 1793 D (Latin); 1813 D (Latin); 1822 D; 1825 D; 1829 (Latin); 1833 D; 1837 D; 1844 D; 1846 C/D (Herbert); 1847 (12mo, with Archimedes); 1848 (AET); 1853; 1856 C; 1886 D |
| **Beatty, Edward** (791) | 1791 D |
| **James, Thomas** (791) | 1791 bC |
| **Malton, Thomas** (774), *Royal Road* | 1793 (2 vols). The collection has the 1774 edition (UOULHC), which Wallis does not list. |
| **Playfair, John** (792) | 1796; 1797 (?recte 1795.2); 1804 E; 1805 E; 1814 E; 1819 E; 1826 E (Wallace); 1831 E; 1836 E (Davidson); 1844 E; 1846 E (Kelland); 1851 (?Playfair, Davidson); 1856 Calcutta; 1859 E; 1861; 1867 E |
| **Vilant, Nicholas** (797) | 1797 X; 1798 E (includes 1797 vol.) |
| **Bonnycastle, John** (780) | 1798; 1803; 1808; 1811; 1818 |
| **Ingram, Alexander** (799) | 1799 E; 1819 E; 1846 E (Trotter); 1847 (Trotter); 1857 E; 1859 |
| **Horsley, Samuel** (769) | 1802 O; 1803 O |
| **Robertson, Abraham** (792), *proportional magnitudes* | 1804 O |
| — anon., *Schemata geometrica* (806α) | 1806 O (Latin); 1844 O (new edition) |
| **Lax, William** (807), *Remarks* | 1807 C |
| **Walker, John** (808) | 1808 D; 1827 |
| **Leslie, John** (809) | 1809 E; 1811 E; 1817 E; 1820 E; 1828 E |
| **Keith, Thomas** (787) | 1814; 1820; 1827; 1840 |
| **Williams, W.** (817) | 1817 (12mo) |
| **Exley, Thomas** (818), *Parallel Lines* | 1818 |
| **Bland, Miles** (816) | 1819 C; 1821 C; 1827 C |
| **Cresswell, Daniel** (811) | 1819 C (2 vols); 1825 C; 1840; 1841 |
| — anon. (EX) | 1821 D |
| **Brasse, John** (823) | 1823 (18mo); 1824; 1825; 1826; 1832; 1844 (cards); 1848 (cards); 1849 (reissue of the 5th edition); 1862 |
| **Garde, Richard** (824) | 1824 |
| **Luby, James** (824) | 1824 D; 1833 D; 1848 |
| **Darley, George** (826), *System* | 1826; 1844 |
| **Phillips, George** (823) | 1826 (Peyrard) |
| **Thompson, Thomas Perronet** (827) | 1827; 1830; 1833; 1834; 1836 Paris (French, van Tenac); 1840 (*Theory of Parallels … Spiral*) |
| **Williams, Jackson Muspratt** (827) | 1827; 1829; 1833; 1837; 1838; 1840; 1848; 1854; 1858 |
| **Wright, John Martin Frederick** (825) | 1827 (Hirsch, Ross); 1829 C; 1838 |
| **Lardner, Dionysius** (820) | 1828; 1830; 1832; 1834; 1836; 1838; 1843; 1845; 1846; 1848; 1849; 1855 |
| **Wallace, Robert** (822) | 1831 G; 1832 G (?recte 1831); 1852 (×2); 1855; 1881 |
| **Young, John Radford** (823) | 1833; 1838; 1844; 1854 (Orr's *Circle of the Sciences*); 1870 |
| **Thomson, James** (819) | 1834 E; 1837 E; 1844; 1845; 1852; 1853; 1854; 1855; 1856; 1857 Belfast; 1860; 1862; 1887 |
| — anon., *Enunciations and corollaries* (835α) | 1835 (16mo) |
| **Bell, Andrew** (834) | 1836 E; 1846 E (with Key); 1851 E; 1855 E; 1858 E (reissue of 1846); 1860 |
| **De Morgan, Augustus** (828), *Connexion* | 1836 |
| **Edwards, Joseph** (836) | 1836 E; 1838; 1842 (*Enunciations, figures*); 1852 |
| **Powell, Baden** (828), *Ratio and Proportion* | 1836 O |
| **Wedgwood, Hensleigh** (836) | 1836; 1856 |
| "A Graduate" (837α), *Companion* | 1837 |
| — anon. (838α) | 1838 |
| **Day, Alfred** (839) | 1839 |
| **Cooley, William Desborough** (839) | 1840 (2 vols, EKX); 1840; 1852; 1852 (*Figures*) |
| **Denison, Joseph** (840) | 1840 (?prob. 1841); 1841 (appendix to the 1840 vol.) |
| **Byrne, Oliver** (835) | 1841; **1847** (4to, the coloured-diagram *Elements*); 1848 |
| **Dunlop, William** (841) | 1841 D |
| **Rutherford, William** (841) | 1841; 1847 |
| "Graduate T.C.D." (842α), *Theorems and Problems* | 1842 D |
| — anon. (842α), *fifth book … algebraically proved* | 1842 D |
| — anon. (842α), books I–VI, XI, XII | 1842 |
| **Narrien, John** (833), *Sandhurst Course* ii | 1842 |
| **Blakelock, Ralph** (828) | 1843; 1847; 1860; 1866; 1876 |
| — anon. (845α), *Euclid in syllogisms* | 1845 C |
| — anon. (842α), *Euclid in paragraphs* | 1845 C |
| **Geraghty, W.** (845) | 1845 D; 1846 |
| **Potts, Robert** (845) | 1845 C; 1846 (school edition); 1847 C; 1850 C (school edition); 1851; 1853 (×2); 1855; 1860; 1861; 1862; 1864 (?reissue of 1860); 1865; 1868; 1873 (school edition); 1884; 1886 |
| **Trotter, James** (835) | 1845 (?recte 1846) |
| — anon., Simson "with 500 select problems" | 1846 C (2 vols) |
| **Colenso, John William** (835) | 1846 (2 vols); 1847; 1849; 1859; 1874; 1879; 1880 |
| **Holyoake, George Jacob** (847) | 1847; 1848 |
| **Mason, Charles Peter** (847) | 1847; 1854; 1872 |
| **Trollope, William** (847) | 1847 |
| — anon. (848α) | 1848 C |
| **Lowres, Jacob** (849) | 1849; 1852 |
| **Tate, Thomas Turner** (844) | 1849; 1850; 1851; 1852; 1853; 1880 |
| **Law, Henry** (846), *Rudimentary principles* | 1853; 1855; 1874; 1876 |
| **Haughton, Samuel** (849), with Galbraith | 1856; 1863 |
| **Bryce, James** (837), with Munn | 1874; 1882; 1883 |

**After 1750: about 330 missing entries.**

The post-1750 Wallis entries already in the collection are 8CUL9S/RYM881 (Barrow 1751), Glasgow_1756 and QX7XH4 (Simson 1756), 2EUGZU (Gregory 1761), 1PBNLD (Gregory 1787), London_1789 (Bonnycastle), Edinburgh_1795 (Playfair) and 97ADCZ (Elrington 1802).

---

## 3. Wallis entries with no contents stated

The Contents column is blank for these entries, so the Elements-only rule can't be applied. None of them is in the collection.

| Date | Entry | Remark |
|---|---|---|
| 1604 | 2L Oliver, Thomas. STC 18809, BMW 601, 4to, Cambridge | Thomas Oliver, Cambridge 1604 |
| 1675 | 1? Barrow, Isaac. Cambridge | Riccardi 1675.1; Wallis gives no language or format |
| 1708 | 1E Keill, John (698) | |
| 1711 | 1L Bernard, Edward (688), 8vo, Oxford | |
| 1752 | Hallifax, William (685) | |
| 1774 | 1 Simson, Robert (723) | |
| 1789 | 6 Williamson, J. 4to, London, 2 vols | Wallis: "recte 1781–8", i.e. a Riccardi ghost of the Williamson set |
| 1792 | E Keill, John (11) | |
| 1808 | 3E Lax, William, 8vo, London | Wallis: "? recte 1807" (Riccardi ghost) |
| 1815 | 2G Simson, Robert | German. Wallis: "= 1815.3" |
| 1816 | G Simson, Robert | German |
| 1818 | F Leslie, John, 4to, Paris | French translation (Hachette) |
| 1821 | 1E Leslie, John | Wallis: "? recte 1820" |
| 1824 | 3 (no editor) | Bare Riccardi number |
| 1839 | 3E Cooley, W. D., 12mo, London (×2, one titled *Figures … Enunciations*) | |
| 1842 | E Bland, Miles (4), 8vo, London | |
| 1845 | 9E Kent, Henry | Wallis: "probably publisher rather than editor" |
| 1846 | E Playfair, John, 8vo, Edinburgh, with A. Bell | |
| 1849 | 6E Kling, J., 8vo, London | "chess" |
| 1851 | 7E Lardner, D. (11), 8vo, London | "? recte 1855" |
| 1858 | E Young, Thomas (810), 16mo, London | |
| 1860 | G Potts, Robert, Hanover (von Allen) | German |
| 1875 | 3E Bryce, J. | "? recte 1874" |
| 1879 | E Playfair, J. (14), Edinburgh | |

Excluded under the Elements-only rule (for the record): 1675 Barrow (D), 1723 R. Simpson (P), 1756 Jack (D), 1776 and 1777 Simson (P), 1792 and 1794 Playfair (P), 1796 W. Wallace (P), 1825 Newton (X+), 1829 Cresswell (X), 1837 Simson German (P), 1847 and 1848 Potts (KX), 1849 Colenso (KX), 1852 Cooley (KX).

---

## 4. ListaTitulos (Spanish/Iberian Euclids): missing entries

| Author | Title (as listed) | Books | Missing editions | Notes |
|---|---|---|---|---|
| Ignacio Stafford | *Elementos Mathematicos* | I–VI, XI | Lisbon 1634 | |
| Lorenzo de San Nicolás | *Arte y Uso de la Arquitectura* I (second edition) and II | I, V, VII | **Madrid 1639 (pt I, first edition; not on the Lista)**, Madrid 1667 (pt I, *segunda impresión*), Madrid 1665 (pt II; sources date it variously 1663–1665), 1736, 1796 | The 1639 first edition of part I was added from secondary sources. The 1736 edition follows the 1667 reprint for part I. |
| Andrés Puig | *Arithmetica especulativa y practica y arte de algebra … con la explicacion de … los Libros quinto, septimo, octavo, nono y decimo …* | V, VII–X | Barcelona 1672, 1711, 1715, 1745 | |
| Sebastián Fernández de Medrano | *Los Seis Primeros Libros, Onze y Doze, de los Elementos de Euclides* | I–VI, XI, XII | **Antwerp 1708, 1728** | Brussels 1688 and 1701 are in the collection |
| José Chafrion (attributed) | *Escuela de Palas* | I–VI, XI, XII | Milan 1693 | |
| Pedro Ulloa | *Elementos Mathematicos* | I–VI, XI, XII | Madrid 1706 | |
| Tomás Vicente Tosca | *Compendio Mathematico*, Tomo I | I–VI, XI, XII | Valencia 1707, 1757, 1760, 1794; Madrid 1727 | |
| Joseph Deu y Abella | *Euclides. Geometria Especulativa y Practica de los Planos y Solidos* | I–VI, XI, XII | Zaragoza 1723 | |
| Antonio Gabriel Fernández Rodríguez | *Compendio de la Geometria Elementar, Aritmetica Inferior, y Trigonometria Plana, y Espherica* | I–VI, XI, XII | Sevilla 1735, 1742, 1778, 1788 | |
| Gaspar Alvarez | *Elementos Geometricos de Euclides* | I–VI, XI, XII | Madrid 1739 | |
| Blas Martínez de Velasco | (a) *Explicacion del libro sexto de los Elementos*; (b) *Los Seis Libros Primeros de los Planos y los onze y doze de los solidos* | (a) VI; (b) I–VI, XI, XII | (a) Cádiz 1738; (b) Puerto de Santa María 1747 | |
| Robert Simson (Spanish translation) | *Los seis primeros libros y el undecimo y duodecimo de los Elementos* | I–VI, XI, XII | Madrid 1774 | The collection has the 1768 Lisbon Portuguese translation (H5LJ0J), not this one |
| Pedro Giannini | *Curso Matematico*, Tomo I | I–VI, XI, XII | Madrid 1779; Valladolid 1803 | |

**ListaTitulos: 13 works, 30 missing editions** (29 from the Lista, plus the 1639 San Nicolás).

Already in the collection: Seville_1576 (Zamorano), Alcala_1637 (Carduchi), bib-146 and bib-145 (Zaragoza 1671 and 1678), Brussels_1688 and Brussels_1701 (Medrano), Brussels_1689 (Kresa), Barcelona_1698 (Larrando).

---

## 5. Differences between the sources and our records

These are items we already hold, or Wallis entries resolved against our holdings, where the sources disagree with `items_print.csv` or the CSV itself looks wrong.

### D1. Barrow, Latin 8vo, London: Wallis 1688 vs our London_1687

Wallis lists a Barrow Latin 8vo, London, **1688** (Riccardi 1688.1, no Wing number). The collection has **London_1687** (Abel Swalle).

An online check found no London edition of 1688:

- ESTC (via the Grub Street Project listing) has only the 1687 Swalle imprint, ESTC R232660 (Wing E3395A), between the 1686 English and the 1705 English editions.
- Library catalogues (ECU, Texas A&M, Wellcome) also show only 1687. One ECU record of the 1687 Swalle imprint is a title-page-only fragment, so this may be a reissue of the 1685 Mearne sheets (Wing E3395) under a new title page. That is unconfirmed.

Conclusion: Wallis's 1688 is most likely Riccardi's date for the 1687 Swalle issue. It is **not** counted as missing. To settle it for certain, check Wing (2nd ed.) or ESTC directly for a 1688 issue.

### D2. Format disagreements on items we hold

A second edition from the same year could be hiding behind any of these.

| Key | Item | Our format | Wallis format | Remark |
|---|---|---|---|---|
| London_1678 | Barrow, Latin (Redmayne) | 8 | 12 | Wing E3394. One bookseller describes it as "small 8vo". |
| London_1686 | Barrow, English (Hussey) | 12 | 8 | Wing E3399A. Lowndes dates it 1696. |
| London_1705 | Barrow, English (Redmayne) | 12 | 8 | |
| Oxford_1685 | Dechales/Hallifax, English | 4 | 8 | Wing E3400 |
| VQ0ZL6 | Whiston/Tacquet, English, 1727 | 4 | 8 | |

### D3. Items matched to a Wallis entry with qualifications

- **London_1680–81** (Moore, *A New Systeme of the Mathematicks*) covers both Wallis's 1680 Perkins entry ("parts of next") and the 1681 Moore entry.
- **UOULHC** (Malton, *Royal Road to Geometry*, 1774) is not listed by Wallis, who has only the 1793 edition (BMW 774). The 1793 edition is listed as missing above.

### D4. Data problems in `items_print.csv`

- **YYSO2D** (Frankfurt 1600, *Quaestiones geometricae in Euclidis & P. Rami …*): the author is recorded as *Walther Hermann Ryff*. This work is by **Peter (Petrus) Ryff** of Basel, the same author as Wallis's 1665 Oxford reprint.
- **Alcala_1637** (Luis Carducci): the language is recorded as `DUTCH, LATIN`. The Lista gives the title as *Elementos Geometricos de Euclides Philosofo Megarense*, which is Spanish.
- **Oxford_1705 and F2WVY3**: both are Scarburgh, *The English Euclide*, Oxford 1705, and appear to be duplicate rows.

### Sources used for the online checks

- Grub Street Project, Euclid works: https://grubstreetproject.net/people/11633/works
- ECU catalogue (1687 Swalle, Wing E3395A): https://catalog.lib.ecu.edu/catalog/5353413
- Texas A&M catalogue: https://libcat.library.tamu.edu/Record/in00004191873 and https://libcat.library.tamu.edu/Record/in00004335504
- Wellcome Collection (1685 Mearne): https://wellcomecollection.org/works/f5v9gdwh
- San Nicolás publication history: https://en.wikipedia.org/wiki/Lorenzo_de_San_Nicol%C3%A1s ; https://revistas.ucm.es/index.php/ANHA/en/article/view/ANHA0404110157A
