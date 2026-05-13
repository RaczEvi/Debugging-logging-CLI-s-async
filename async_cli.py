import sys
import logging
import asyncio


logging.basicConfig(level=logging.INFO)


async def feldolgoz(szam):
    logging.info("Feldolgozás: " + str(szam))
    await asyncio.sleep(1)
    return szam * 2


async def main():
    logging.info("Program elindult")

    szamok = []

    for adat in sys.argv[1:]:
        try:
            szam = int(adat)
            szamok.append(szam)
        except ValueError:
            logging.error("Nem szám: " + adat)

    feladatok = []

    for szam in szamok:
        feladatok.append(feldolgoz(szam))

    eredmenyek = await asyncio.gather(*feladatok)

    logging.info("Eredmény: " + str(eredmenyek))
    print("Eredmények:", eredmenyek)


asyncio.run(main())