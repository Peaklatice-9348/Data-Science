import matplotlib.pyplot as mp
import numpy
#linegraph
list_x = [-10, -9, -8, -7, -6, -5, -4, -3, -2, -1, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
list_y = [80, 63, 48, 35, 24, 15, 8, 3, 0, -1, 0, 3, 8, 15, 24, 35, 48, 63, 80, 99]
mp.figure(figsize=(15,10))
mp.get_current_fig_manager().set_window_title('new graph')
mp.plot(list_x,list_y,marker='x',linewidth=1,color='black',markeredgecolor='red',linestyle='--',markersize=7)
#markers: o=circle *=star s=square ^=triangle D=diamond shape + x .
#linestyle: normal line = - dashed line = -- dotted line = : dash dotted line = -.
mp.xlabel('X values',{'style':'italic','size':15,'color':'green'})
mp.ylabel('Y values',{'style':'italic','size':15,'color':'blue'})
mp.title('y= 2x + x^2',{'style':'italic','size':30,'color':'black'})
mp.xticks(list_x)
mp.yticks(range(0,101,10))
mp.grid(True)
mp.show()
#bargraph
months = ['Jan','Feb','Mar','Apr','May','Jun']
days = numpy.random.randint(0,28,6)
mp.bar(months,days)
mp.show()
#piechart
activities = ['sleeping','school','eating','free time','revision','online class','blinking']
hours = [9.9,6.5,0.5,4.5,1.5,1,0.1]
mp.pie(hours,explode=(0,0,0.1,0,0,0,1),labels=activities)
mp.show()
