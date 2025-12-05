from django.shortcuts import render

def home(request):
    context = {
        "player": {
            "name": "Hero",
            "health": 100,
            "strength": 50,
            "inventory": ["Potion", "Shield"],
            "gold": 0,
        },
        "monsters": [
            {"name": "Goblin", "health": 30, "strength": 10, "gold": 10},
            {"name": "Orc", "health": 50, "strength": 20, "gold": 20},
            {"name": "Dragon", "health": 200, "strength": 100, "gold": 500},
        ]
    }

    return render(request,'dgame/homepage.html',context)

# Create your views here.
