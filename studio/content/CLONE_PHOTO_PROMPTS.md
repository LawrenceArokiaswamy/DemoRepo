# Clone training photos: ChatGPT prompts

Use these to make the 20 training photos (plan §8) from one real reference photo of the owner.

## Before you start (important)

1. **Real photos beat AI photos.** Each AI image changes the face a little, and the clone learns from whatever face it is given. Use real photos wherever possible:
   - Real photos from your gallery: solo, clear face, recent.
   - Phone selfies with a timer or a phone propped on a shelf.
   - A 30–60 s video of you talking to the camera: Claude can pull 10+ sharp frames from different angles out of one video.
   - Use ChatGPT images only to fill the gaps.
2. **Use the best reference photo you have:** face straight at the camera, even light, no blur. A photo where you look sideways (like the cake photo) works, but a front-facing one gives better likeness.
3. **Start every image from the ORIGINAL real photo, in a NEW ChatGPT chat.** Never make an AI image from another AI image; the face drifts further each time.
4. **Check each result side by side with a real photo** before sending it. Reject it if anything differs: face shape, eyes, nose, beard, hairline, skin tone, age, or weight. Send only the ones that clearly look like you.
5. **Download the full-size file** and send it as a file, not through WhatsApp.

## Base prompt (paste first, then add one line from the shot list)

```
Use the person in the attached photo. Keep his identity EXACTLY the same: same face shape, eyes, eyebrows, nose, lips, teeth, ears, beard length and shape, hairline and hairstyle, skin tone, age and body build. Do not beautify, slim, smooth skin, or change age. Only that one person in the image.
Photorealistic photo shot on an iPhone rear camera, natural skin texture with pores, sharp focus on the face, no portrait-mode background blur, no filters, no text, no watermark. Vertical 4:5 frame.
Shot: [PASTE ONE LINE FROM THE SHOT LIST]
```

## Outfits and places (keep these consistent)

- **Outfit A (signature, on-camera look):** plain black crew-neck T-shirt
- **Outfit B:** olive green hoodie (as in the reference photo)
- **Outfit C:** white button-down shirt, top button open
- **Outfit D:** navy blazer over a plain white T-shirt
- **Places:** (1) home office with a desk, laptop and soft window light; (2) plain light-grey wall indoors; (3) outdoor park in open shade; (4) modern café

## Shot list (20)

| # | Paste this as the "Shot:" line |
|---|---|
| 1 | Head-and-shoulders close-up, facing the camera straight on, neutral relaxed expression, outfit A, plain light-grey wall, soft window light. |
| 2 | Head-and-shoulders close-up, facing the camera straight on, gentle closed-mouth smile, outfit A, home office background, soft window light. |
| 3 | Head-and-shoulders close-up, facing the camera straight on, big natural smile showing teeth, outfit B, plain light-grey wall. |
| 4 | Head-and-shoulders close-up, head and body turned three-quarters to his left, eyes to camera, neutral expression, outfit A, home office. |
| 5 | Head-and-shoulders close-up, turned three-quarters to his left, eyes to camera, smiling, outfit C, café background. |
| 6 | Head-and-shoulders close-up, turned three-quarters to his right, eyes to camera, neutral expression, outfit A, plain light-grey wall. |
| 7 | Head-and-shoulders close-up, turned three-quarters to his right, eyes to camera, smiling, outfit D, outdoor park in open shade. |
| 8 | Head-and-shoulders close-up, full side profile facing left, neutral expression, outfit A, plain light-grey wall, even light. |
| 9 | Head-and-shoulders close-up, full side profile facing right, neutral expression, outfit B, plain light-grey wall, even light. |
| 10 | Head-and-shoulders close-up, camera slightly above eye level looking down a little, smiling up at the camera, outfit C, home office. |
| 11 | Head-and-shoulders close-up, camera slightly below eye level looking up a little, confident calm expression, outfit D, outdoor park in open shade. |
| 12 | Head-and-shoulders close-up, facing the camera, captured mid-sentence while talking, mouth slightly open, eyebrows raised, outfit A, home office. |
| 13 | Head-and-shoulders close-up, facing the camera, serious thoughtful expression, outfit C, plain light-grey wall. |
| 14 | Waist-up shot, facing the camera, explaining something with both hands open in front of his chest, outfit A, home office. |
| 15 | Waist-up shot, turned three-quarters to his left, gesturing with one hand while talking, outfit D, café. |
| 16 | Waist-up shot, turned three-quarters to his right, arms relaxed, slight smile, outfit B, outdoor park in open shade. |
| 17 | Waist-up shot, facing the camera, laughing naturally, outfit C, café. |
| 18 | Full-body shot, standing naturally facing the camera, hands relaxed at his sides, outfit D, outdoor park in open shade. |
| 19 | Full-body shot, standing turned three-quarters, one hand in pocket, outfit A, plain light-grey wall indoors. |
| 20 | Waist-up "brand shot": seated at a desk with a laptop, facing the camera as if presenting the news, confident smile, outfit A, home office with soft window light. |

## After generating

- Keep only images that clearly look like you.
- Put them in a folder named `clone-photos` and send them (originals). Claude stores them in `personal/` (git-ignored, never committed).
- Also send the 30–60 s talking video if possible; it adds real angles and motion.
