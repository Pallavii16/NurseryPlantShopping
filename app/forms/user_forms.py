from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, TextAreaField
from wtforms.validators import DataRequired, Length, EqualTo, Optional


class ProfileForm(FlaskForm):
    first_name = StringField('First Name', validators=[
        DataRequired(),
        Length(min=2, max=50)
    ])
    last_name = StringField('Last Name', validators=[
        DataRequired(),
        Length(min=2, max=50)
    ])
    phone = StringField('Phone Number', validators=[
        Optional(),
        Length(max=20)
    ])
    address = TextAreaField('Address', validators=[
        Optional(),
        Length(max=500)
    ])
    city = StringField('City', validators=[
        Optional(),
        Length(max=100)
    ])
    state = StringField('State', validators=[
        Optional(),
        Length(max=100)
    ])
    pincode = StringField('PIN Code', validators=[
        Optional(),
        Length(max=10)
    ])
    submit = SubmitField('Update Profile')


class AddressForm(FlaskForm):
    full_name = StringField('Full Name', validators=[
        DataRequired(),
        Length(min=2, max=100)
    ])
    phone = StringField('Phone Number', validators=[
        DataRequired(),
        Length(min=10, max=20)
    ])
    address = TextAreaField('Address', validators=[
        DataRequired(),
        Length(max=500)
    ])
    city = StringField('City', validators=[
        DataRequired(),
        Length(max=100)
    ])
    state = StringField('State', validators=[
        DataRequired(),
        Length(max=100)
    ])
    pincode = StringField('PIN Code', validators=[
        DataRequired(),
        Length(min=6, max=10)
    ])
    landmark = StringField('Landmark (Optional)', validators=[
        Optional(),
        Length(max=200)
    ])
    submit = SubmitField('Save Address')


class ChangePasswordForm(FlaskForm):
    current_password = PasswordField('Current Password', validators=[
        DataRequired()
    ])
    new_password = PasswordField('New Password', validators=[
        DataRequired(),
        Length(min=6, message='Password must be at least 6 characters')
    ])
    confirm_password = PasswordField('Confirm New Password', validators=[
        DataRequired(),
        EqualTo('new_password', message='Passwords must match')
    ])
    submit = SubmitField('Change Password')















