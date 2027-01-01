import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from check_puzzle import check
from engine import creator, grid, learn, player

WORDS = "TRAILER WICKET ALBUM BUDGET MEDAL MERGER ACTOR SINGER STRIKE ALDI ARSENAL RINALDI OPERA TARIFF GOAL RADIO".split()
POOL = [{"answer": w, "article": f"N{i}", "topic": "sports", "bucket": creator.BUCKETS[i % 4], "clue": "Mystery"}
        for i, w in enumerate(WORDS)]
MIX = {b: 2 for b in creator.BUCKETS}
NEWS = [{"id": "N1", "topic": "sports", "title": "Sport head", "body": "SPORTBODY"},
        {"id": "N2", "topic": "entertainment", "title": "Film head", "body": "FILMBODY"}]


class Engine(unittest.TestCase):
    def built(self, seed):
        rows, words = grid.build(POOL, MIX, seed, 0.3)
        return rows, words

    def test_grids_pass_official_checker(self):
        for seed in range(24):
            rows, words = self.built(seed)
            fake = lambda m, s, u, sch, e: {"word": u.split("\n")[1].split(":")[0], "guess": "", "known_by": "obscure"}
            plays = [player.play(p, words, NEWS, fake) for p in player.PERSONAS]
            p = {"puzzle_id": "t", "news_date": "2026-12-30", "grid": rows, "plays": plays, "words": [
                {**w, "source": {"title": "t", "url": "http://x", "published_date": "2026-12-30"}} for w in words]}
            self.assertEqual(check(p), [])
            self.assertEqual({b: sum(w["bucket"] == b for w in words) for b in MIX}, MIX)
            self.assertEqual([len(x["attempts"]) for x in plays], [3, 4, 6])
            self.assertTrue(all(x["gave_up"] for x in plays))

    def test_player_never_receives_unsolved_answers(self):
        _, words = self.built(1)
        prompts = []

        def fake(m, system, user, sch, e):
            prompts.append(system + user)
            return {"word": words[0]["id"], "guess": "ZZZ", "known_by": "obscure"}
        player.play("current_affairs_fan", words, NEWS, fake)
        for w in words:
            self.assertFalse(any(w["answer"] in p for p in prompts))

    def test_personas_only_read_their_topic(self):
        s = player.system_prompt("sports_fan", NEWS)
        self.assertIn("SPORTBODY", s)
        self.assertIn("Film head", s)
        self.assertNotIn("FILMBODY", s)

    def test_unread_obscure_answers_do_not_count(self):
        _, words = self.built(2)
        def fake(group):
            def f(m, system, user, sch, e):
                wid = user.split("\n")[1].split(":")[0]
                return {"word": wid, "guess": next(w["answer"] for w in words if w["id"] == wid), "known_by": group}
            return f
        self.assertEqual(player.play("sports_fan", words, NEWS, fake("followers"))["words_solved"], 0)
        self.assertEqual(player.play("sports_fan", words, NEWS, fake("everyday"))["words_solved"], 8)
        read = [{**NEWS[0], "body": " ".join(w["answer"] for w in words)}, NEWS[1]]
        self.assertEqual(player.play("sports_fan", words, read, fake("followers"))["words_solved"], 8)
        self.assertEqual(player.play("entertainment_fan", words, read, fake("followers"))["words_solved"], 0)

    def test_short_word_cannot_hide_inside_longer_one(self):
        cells = {(r, 3): ch for r, ch in enumerate("ALDI", 3)}
        self.assertEqual(grid._fits(cells, "RINALDI", 0, 3, False), 0)

    def test_leak_check(self):
        self.assertTrue(creator._leaks("SINGER", "Someone who is singing"))
        self.assertTrue(creator._leaks("ACTOR", "Fact or fiction"))
        self.assertFalse(creator._leaks("SINGER", "Performer adding tour dates"))

    def test_updates_are_limited(self):
        out = learn._limit_mix(MIX, dict(zip(creator.BUCKETS, (8, 0, 0, 0))))
        self.assertEqual((out["headline"], sum(out.values())), (4, 8))
        self.assertEqual(learn._limit_mix(MIX, dict(zip(creator.BUCKETS, (9, 2, 2, 2)))), MIX)


if __name__ == "__main__":
    unittest.main()
