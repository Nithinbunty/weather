<!DOCTYPE html>
<html lang="en">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Netflix - Sign In</title>
    <link rel="stylesheet" href="style.css">
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;700&display=swap" rel="stylesheet">
    <style>
        /* Page specific overrides for Login */
        .login-body {
            background-image: linear-gradient(rgba(0, 0, 0, 0.5), rgba(0, 0, 0, 0.5)), url('https://assets.nflxext.com/ffe/siteui/vlv3/dace47b4-a5cb-4368-80fe-c26f3e77d540/f5b52435-458f-498f-9d1d-ccd4f1af9913/US-en-20231023-popsignuptwoweeks-perspective_alpha_website_large.jpg');
            background-size: cover;
            background-position: center;
            min-height: 100vh;
        }

        .login-nav {
            padding: 20px 4%;
            background: transparent;
        }

        .login-container {
            display: flex;
            justify-content: center;
            align-items: center;
            min-height: 80vh;
            padding: 0 20px;
        }

        .login-card {
            background: rgba(0, 0, 0, 0.75);
            padding: 60px 68px 40px;
            border-radius: 4px;
            width: 100%;
            max-width: 450px;
            min-height: 660px;
        }

        .login-card h1 {
            color: white;
            font-size: 32px;
            font-weight: 700;
            margin-bottom: 28px;
        }

        .input-group {
            position: relative;
            margin-bottom: 16px;
        }

        .input-group input {
            width: 100%;
            padding: 16px 20px;
            border-radius: 4px;
            background: #333;
            border: none;
            color: white;
            font-size: 16px;
        }

        .input-group input:focus {
            background: #444;
            outline: none;
        }

        .login-btn-main {
            width: 100%;
            padding: 16px;
            font-size: 16px;
            font-weight: 700;
            margin-top: 24px;
            background-color: #e50914;
            color: white;
            border: none;
            border-radius: 4px;
            cursor: pointer;
            margin-bottom: 12px;
        }

        .login-help {
            display: flex;
            justify-content: space-between;
            color: #b3b3b3;
            font-size: 13px;
            margin-bottom: 40px;
        }

        .login-help a {
            color: #b3b3b3;
            text-decoration: none;
        }

        .signup-now {
            color: #737373;
            font-size: 16px;
        }

        .signup-now span {
            color: white;
            cursor: pointer;
        }

        .signup-now span:hover {
            text-decoration: underline;
        }
    </style>
</head>

<body class="login-body">
    <nav class="navbar login-nav">
        <div class="logo" onclick="window.location.href='index.html'">NETFLIX</div>
    </nav>

    <div class="login-container">
        <div class="login-card">
            <h1>Sign In</h1>
            <form onsubmit="event.preventDefault(); alert('Sign In Simulated!'); window.location.href='index.html';">
                <div class="input-group">
                    <input type="email" placeholder="Email or phone number" required>
                </div>
                <div class="input-group">
                    <input type="password" placeholder="Password" required>
                </div>
                <button type="submit" class="login-btn-main">Sign In</button>

                <div class="login-help">
                    <div>
                        <input type="checkbox" id="remember"> <label for="remember">Remember me</label>
                    </div>
                    <a href="#">Need help?</a>
                </div>
            </form>

            <div class="signup-now">
                New to Netflix? <a href="signup.html" style="color: white; text-decoration: none;">Sign up now</a>.
            </div>
            <br>
            <p style="font-size: 13px; color: #8c8c8c;">
                This page is protected by Google reCAPTCHA to ensure you're not a bot.
            </p>
        </div>
    </div>
</body>

</html>