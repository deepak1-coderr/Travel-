# Trivia Digital Scoop website

Static site, no framework or server needed.

## Deploy
1. Back up the current website.
2. Upload everything inside `site/` to the web root (include the hidden `.htaccess`).
3. Turn on the contact form: open the live site, send one test enquiry, then click the
   activation link FormSubmit emails to triviadigitalscoop@gmail.com (check spam).
   Send a second test and confirm it arrives. Until then enquiries are NOT delivered.
4. Submit https://triviadigitalscoop.com/sitemap.xml in Google Search Console.

## Edit
Text, services, portfolio and contacts: `build/build.py`, then `python3 build/build.py`.
Colours and layout: `site/assets/style.css`.

## Replace when available
- Official logo (the current mark is a placeholder).
- Real portfolio images in the "Our Work" section (current pieces are labelled concepts).
- Genuine client testimonials, with permission.
- Confirm the Facebook URL and the Google Maps pin.
