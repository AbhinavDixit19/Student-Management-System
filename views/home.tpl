<html>
<head>
    <title> SMS by Abhinav </title>
    <style>
        * { font-size: 40px; text-align:center; margin:auto; }
        body { background-color:linen; }
        .nav { background-color:black; }
        .nav a { color:white; text-decoration:none; margin:5%; }
        table { width:80%; }
    </style>
</head>
<body>
    <div class="nav">
        <a href="/"> Home </a>
        <a href="/create"> Create </a>
    </div>
    <br/>
    <h1> Home Page </h1>

    <table border="5">
        <tr>
            <th> Rno </th>
            <th> Name </th>
            <th> Marks </th>
            <th> Edit </th>
            <th> Delete </th>
        </tr>

        % for m in msg:
        <tr>
            <td>{{ m[0] }}</td>
            <td>{{ m[1] }}</td>
            <td>{{ m[2] }}</td>
            <td><a href="/edit/{{ m[0] }}"> Edit </a></td>
            <td><a href="/delete/{{ m[0] }}"> Delete </a></td>
        </tr>
        % end
    </table>
</body>
</html>
