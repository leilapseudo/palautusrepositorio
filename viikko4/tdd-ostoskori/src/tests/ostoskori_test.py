import unittest
from ostoskori import Ostoskori
from ostos import Ostos
from tuote import Tuote

class TestOstoskori(unittest.TestCase):
    def setUp(self):
        self.kori = Ostoskori()

    def test_ostoskorin_hinta_ja_tavaroiden_maara_alussa(self):
        self.assertEqual(self.kori.hinta(), 0)
        self.assertEqual(self.kori.tavaroita_korissa(), 0)

    def test_yhden_tuotteen_lisaaminen(self):
        tuote = Tuote("maito", 5)
        self.kori.lisaa_tuote(tuote)
        self.assertEqual(self.kori.tavaroita_korissa(), 1)

    def test_yhden_tuotteen_lisaamisen_jalkeen_hinta(self):
        tuote = Tuote("maito", 5)
        self.kori.lisaa_tuote(tuote)
        self.assertEqual(self.kori.hinta(), 5)

    def test_kaksi_eri_tuotetta_korissa(self):
        tuote1 = Tuote("maito", 5)
        tuote2 = Tuote("leipa", 3)
        self.kori.lisaa_tuote(tuote1)
        self.kori.lisaa_tuote(tuote2)
        self.assertEqual(self.kori.tavaroita_korissa(), 2)

    def test_kahden_eri_tuotteen_yhteishinta(self):
        tuote1 = Tuote("maito", 5)
        tuote2 = Tuote("leipa", 3)
        self.kori.lisaa_tuote(tuote1)
        self.kori.lisaa_tuote(tuote2)
        self.assertEqual(self.kori.hinta(), 8)

    def test_saman_tuotteen_lisaaminen_kahdesti(self):
        tuote = Tuote("maito", 5)
        self.kori.lisaa_tuote(tuote)
        self.kori.lisaa_tuote(tuote)
        self.assertEqual(self.kori.tavaroita_korissa(), 2)


    def test_saman_tuotteen_lisaaminen_kahdesti_kaksinkertaistaa_hinnan(self):
        tuote = Tuote("maito", 5)
        self.kori.lisaa_tuote(tuote)
        self.kori.lisaa_tuote(tuote)
        self.assertEqual(self.kori.hinta(), 10)

    def test_yhden_tuotteen_lisaamisen_jalkeen_ostokset(self):
        tuote = Tuote("maito", 5)
        self.kori.lisaa_tuote(tuote)
        self.assertEqual(len(self.kori.ostokset()), 1)

    def test_yhden_tuotteen_lisaaminen_luo_ostos_olion(self):
        tuote = Tuote("maito", 5)
        self.kori.lisaa_tuote(tuote)

        ostokset = self.kori.ostokset()
        self.assertEqual(len(ostokset), 1)
        self.assertIsInstance(ostokset[0], Ostos)
        self.assertEqual(ostokset[0].tuotteen_nimi(), "maito")
        self.assertEqual(ostokset[0].lukumaara(), 1)

    def test_kaksi_eri_tuotetta_luo_kaksi_ostos_oliota(self):
        maito = Tuote("maito", 5)
        leipa = Tuote("leipa", 3)
        self.kori.lisaa_tuote(maito)
        self.kori.lisaa_tuote(leipa)

        ostokset = self.kori.ostokset()
        self.assertEqual(len(ostokset), 2)
        self.assertIsInstance(ostokset[0], Ostos)
        self.assertIsInstance(ostokset[1], Ostos)
        self.assertIsNot(ostokset[0], ostokset[1])

    def test_saman_tuotteen_lisaaminen_kahdesti_luo_yhden_ostos_olion(self):
        tuote = Tuote("maito", 5)
        self.kori.lisaa_tuote(tuote)
        self.kori.lisaa_tuote(tuote)

        ostokset = self.kori.ostokset()
        self.assertEqual(len(ostokset), 1)
        self.assertIsInstance(ostokset[0], Ostos)

    def test_saman_tuotteen_lisaaminen_kahdesti_paivittaa_ostos_lukumaaran(self):
        tuote = Tuote("maito", 5)
        self.kori.lisaa_tuote(tuote)
        self.kori.lisaa_tuote(tuote)

        ostokset = self.kori.ostokset()
        self.assertEqual(len(ostokset), 1)
        self.assertEqual(ostokset[0].tuotteen_nimi(), "maito")
        self.assertEqual(ostokset[0].lukumaara(), 2)
