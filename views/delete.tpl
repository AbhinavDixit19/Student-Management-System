<html>
    <head>
        <title> SMS by Abhinav </title>
        <style>
            *{ font-size: 40px; text-align: center; margin: auto; }
            body{background-color: linen;}
            .nav{background-color: black; }
            .nav a {color: white; text-decoration: none; margin: 5%;}
        </style>
    </head>
    <body>
        <div class="nav">
            <a href="/"> Home </a>
            <a href="/create"> Create </a>
        </div>
        <br/>
        <h1> Delete Page </h1>

        <form method="POST">
            <input type="number" name="rno" placeholder="enter rno" value="{{msg[0] }}" readonly required/> <br/><br/>
            <input type="submit" />
        </form>
    </body>
</html>
