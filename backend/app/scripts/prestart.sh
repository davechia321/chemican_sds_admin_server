#! /usr/bin/env bash
cd ..

set -a
source .dev.env
set +a

# Run migrations
alembic upgrade head

# Create initial data in DB
echo -e "Enter superuser email. ex) f-oda+admin@good-mgr.com"
read -p "Email: " user_email

if [ "$user_email" = "" ]; then
    echo "Please enter email."
    exit 1
fi

echo -e "\nEnter superuser password: Passwords must contain more than 8 characters and at least one upper case letter, one lower case letter, one number, and one special character."
read -sp "Password: " password

echo -e "\nEnter superuser password again"
read -sp "Password: " password_comfirmation

if [ "$password" != "$password_comfirmation" ]; then
    echo -e "Passwords do not match."
    exit 1
fi

poetry run python app/db/init_db.py $user_email $password