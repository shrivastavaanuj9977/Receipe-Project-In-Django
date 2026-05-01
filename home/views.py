from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def home(request):
   
   peoples = [
       {'name' : "abhijeet Gupta", 'age' : 26},
       {'name' : "Kanchan Shrivastava", 'age' : 16},
       {'name' : "Kashish Shrivastava", 'age' : 20},
       {'name' : "Maanu Shrivastava", 'age' : 16},
       {'name' : "Komal Shrivastava", 'age' : 19},
       {'name' : "Sonal Shrivastava", 'age' : 16}
   ]
   text = """
      Lorem ipsum dolor sit amet consectetur adipisicing elit. Illum magni ea, hic voluptas aut, quaerat nostrum aspernatur exercitationem minima ab veritatis doloremque. Aliquid tempora recusandae ducimus architecto iste, fuga illo atque placeat repellat natus ab, molestiae suscipit quibusdam obcaecati corrupti dolor quam eius libero. Officia, eum rerum dolorum minus temporibus cum numquam aspernatur nostrum consequuntur a ullam alias! Porro dolore nulla sequi, corrupti debitis quos velit possimus quisquam, quibusdam accusamus impedit eum. Aliquid, ullam laboriosam. Fugit magnam numquam aliquam possimus eveniet? Eaque reiciendis amet maxime iusto? Enim esse suscipit nihil eos. Vel veniam ea vero consequuntur labore cumque nisi quibusdam?      
    """ 


   return render(request, 'home/index.html', context={'page' : "Django 2026 Tutorial ", 'peoples' : peoples, 'text' : text})

def about(request):
    context = {'page' : 'About'}
    return render(request, 'home/about.html', context)   



def contact(request):
    context = {'page' : 'Contact'}
    return render(request, 'home/contact.html', context)   


def success_page(request):
    return HttpResponse("Hey I am success page")


