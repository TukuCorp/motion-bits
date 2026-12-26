# Sơn Tinh, Thủy Tinh: a 38 second film in six shots

Look at `board.jpg`, then play `animatic.mp4` (both are made on this machine and not in git).

**The question:** make this film for 150 credits, with up to 60 more for two retakes? Yes or no.

| # | In the film | One action | Picture |
|---|---|---|---|
| 1 | 0-5 s | The flood climbs the posts of the house | already paid (`flood.mp4`) |
| 2 | 5-12 s | Thủy Tinh lifts his arms and the water rises behind him | 30 credits |
| 3 | 12-16 s | One strike: the water breaks on Sơn Tinh's forearms | 30 credits |
| 4 | 16-22 s | He is pushed back, slides, and stops | 30 credits |
| 5 | 22-30 s | He stamps once and the rock lifts him out of the flood | 30 credits |
| 6 | 30-38 s | The hill lifts the house high above the water | 30 credits |

## What the tests taught, and where it is used

- One action in each shot.
- A take is 10 s long; the film uses at most the first 8 s, because the later seconds drift.
- A strike did not push the other man back when both were asked for in one shot. The push is shot 4, on its own.
- Sơn Tinh's chest plate appeared partway through a test. Here it is visible in the first picture of shots 3 and 5, and shot 4 shows only his legs.
- Both arms stay in view. Shots 2 to 6 ask for water of one colour that is not see-through; in the paid shot 1 it is see-through.
- Shot 6 has its own wide picture, because in the flood take the house fills the frame and a rising hill would push it out of the top.

## What the animatic does not show

- Movement: shots 2 to 6 are a first and a last picture, not animation. Only shot 1 is a real take.
- Final sound: what you hear is cut from the test takes.
- Shots 4 and 6 are the least certain. No test has tried a slide or a rising hill with a house on it.

## If the answer is yes

Raise `cap:` in the shot files from 150 to 360 (150 was spent on the tests), then buy and look at one shot at a time:

```
python -X utf8 scripts/omni_shot.py productions/son-thuy/h-omni-film/4-pushed-back.txt --pay 30
```

Start with shot 4, then 6: if either fails twice, stop and change the plan before paying for the others.
