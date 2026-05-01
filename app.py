from flask import Flask,render_template

AppObject =Flask(__name__)
@AppObject.route('/dash')
def test():
    IScheckLog = True
    Fruites =['Apple','Orange','Banana']
    Details ={"Name":"Ajith","Age":"25","town":"Salem"}
    return render_template("Test.html",Fruitesnames=Fruites,Detailscount=Details,CheckLog=IScheckLog)
@AppObject.route('/home/user/<name>')
def namevalue(name):
    return render_template("index.html",Username=name)




if __name__ =="__main__":
    AppObject.run(debug=True)