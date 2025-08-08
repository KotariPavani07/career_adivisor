Video_links = {
    "AI Engineer": "https://www.youtube.com/watch?v=gT1SiZttBDE&pp=ygUOYWkgZW5naW5lZXJpbmfSBwkJxwkBhyohjO8%3D",
    "Engineer": "https://www.youtube.com/watch?v=9Z4wUKBkD94&pp=ygUIZW5naW5uZXI%3D",
    "Data Scientist": "https://www.youtube.com/watch?v=umI0DpJEqPE&pp=ygUOZGF0YSBzY2llbnRpc3Q%3D",
    "Counselor": "https://www.youtube.com/watch?v=dfex5wnWZXI&pp=ygUJY291bnNlbG9y"
}



def get_video_link(mood):
    return Video_links.get(mood)