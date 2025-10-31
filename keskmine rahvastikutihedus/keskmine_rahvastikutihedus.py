elanike_tuh = [5.2, 3.8, 7.0, 4.5, 6.1, 2.9, 8.4, 3.3, 5.7, 4.0, 6.8, 3.1]
pindalad = [120, 95, 200, 150, 110, 80, 175, 100, 130, 90, 140, 105]


kogu_elanikud = sum(elanike_tuh) * 1000
kogu_pindala = sum(pindalad)


keskmine_tihedu = kogu_elanikud / kogu_pindala

print(f"Kogu piirkonna keskmine rahvastikutihedus: {keskmine_tihedu:.2f} km²")