push: 
    python htmldown.py
    git add . 
    git commit -m "build"
    git push
    ssh goose "cd pages && git pull" 