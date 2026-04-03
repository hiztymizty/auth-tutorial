"""Exercise 1 -- Add a "Change Password" Feature to the Flask App.

In this exercise you will extend the Flask web app with a new feature
that lets logged-in users change their password.

You need to make THREE changes:

  1. Add a new route in app.py
  2. Create a new HTML template
  3. Add a link on the dashboard

Follow the step-by-step instructions below, then run checker_1.py
to verify your work.

=========================================================================
STEP 1: Add the /change-password route to app.py
=========================================================================

Open  lessons/level_5_web_login/app/app.py  and add this new route
ABOVE the  if __name__ == "__main__":  block at the bottom.

The route should:
  - Accept both GET and POST methods
  - On GET: check that the user is logged in (session["username"]),
    then render "change_password.html"
  - On POST:
      a. Read three form fields: old_password, new_password,
         confirm_password
      b. Look up the current user in the database by username
      c. Verify old_password against the stored hash
         (use verify_password)
      d. Check that new_password matches confirm_password
      e. Hash the new_password (use hash_password)
      f. UPDATE the user's password in the database
      g. Flash a success message and redirect to /dashboard

Here's the route skeleton to get you started:

    @app.route("/change-password", methods=["GET", "POST"])
    def change_password():
        if "username" not in session:
            flash("Please log in first.", "error")
            return redirect(url_for("login"))

        if request.method == "POST":
            old_password     = request.form.get("old_password", "")
            new_password     = request.form.get("new_password", "")
            confirm_password = request.form.get("confirm_password", "")

            # TODO: Look up user in database
            # TODO: Verify old_password against stored hash
            # TODO: Check new_password == confirm_password
            # TODO: Hash new_password and UPDATE the database
            # TODO: Flash success message and redirect to /dashboard
            pass

        return render_template("change_password.html")


=========================================================================
STEP 2: Create the change_password.html template
=========================================================================

Create a new file:
  lessons/level_5_web_login/app/templates/change_password.html

It should:
  - Extend "base.html"
  - Have a form with method="POST" and action="/change-password"
  - Include three input fields:
      * name="old_password"     (type="password")
      * name="new_password"     (type="password")
      * name="confirm_password" (type="password")
  - Have a submit button
  - Have a link back to /dashboard

Use login.html as a reference for how to structure the template.


=========================================================================
STEP 3: Add a link on the dashboard
=========================================================================

Open  lessons/level_5_web_login/app/templates/dashboard.html

Add a link to /change-password somewhere on the page. For example:

    <a class="link" href="/change-password">Change Password</a>


=========================================================================
TESTING YOUR CHANGES
=========================================================================

1. Start the Flask app:  cd app && python app.py
2. Register a new account (or use an existing one)
3. Log in
4. Click "Change Password" on the dashboard
5. Enter your old password and a new one
6. Log out, then log back in with the NEW password
7. Run the checker:
     python -m lessons.level_5_web_login.exercises.checker_1
"""
