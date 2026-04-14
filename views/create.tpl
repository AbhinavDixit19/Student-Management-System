<html>
<head>
    <title> SMS by Abhinav </title>
    <style>
        * { font-size: 40px; text-align:center; margin:auto; }
        body { background-color:linen; }
        .nav { background-color:black; }
        .nav a { color:white; text-decoration:none; margin:5%; }
    </style>
</head>
<body>
    <div class="nav">
        <a href="/"> Home </a>
        <a href="/create"> Create </a>
    </div>
    <br/>
    <h1> Create Page </h1>

    <form method="POST">
        <input type="number" name="rno" placeholder="enter rno" required/> <br/><br/>
        <input type="text" name="name" placeholder="enter name" required/> <br/><br/>
        <input type="number" name="marks" placeholder="enter marks" required/> <br/><br/>
        <input type="submit"/>
    </form>

    % if msg:
        <h2> {{ msg }} </h2>
    % end
</body>
</html>
