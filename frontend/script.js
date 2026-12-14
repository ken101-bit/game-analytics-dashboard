console.log("Game Analytics Dashboard loaded.")
const totalPlayers = document.getElementById("total-players");
const totalWins = document.getElementById("total-wins"); // Get the element with the ID "total-wins" and assign it to the variable totalWins
const addPlayerForm = document.getElementById("add-player-form"); // Get the element with the ID "add-player-form" and assign it to the variable addPlayerForm
console.log(addPlayerForm); // log the addPlayerForm to the console for debugging purposes
const formMessage = document.getElementById("form-message"); // Get the element with the ID "form-message" and assign it to the variable formMessage
console.log(formMessage); // log the formMessage to the console for debugging purposes
const totalLosses = document.getElementById("total-losses"); // Get the element with the ID "total-losses" and assign it to the variable totalLosses


const totalKills = document.getElementById("total-kills");
const loadMessage = document.getElementById("load-message"); // Get the element with the ID "load-message" and assign it to the variable loadMessage

let editingPlayerId = null; // Initialize a variable called editingPlayerId and set it to null. This variable will be used to keep track of the ID of the player being edited, if any. If no player is being edited, it will remain null.

const cancelEditButton = document.getElementById("cancel-edit"); // Get the element with the ID "cancel-edit" and assign it to the variable cancelEditButton
const playerSearch = document.getElementById("player-search"); // Get the element with the ID "search-input" and assign it to the variable playerSearch
// const is a constant variable, meaning its value cannot be changed after it is assigned. It is used to declare variables that should not be reassigned, providing a way to create read-only references to values. In this case, totalPlayers, totalWins, addPlayerForm, and formMessage are declared as constants because they reference specific elements in the DOM that should not change throughout the execution of the script.
// in short explanation: const is used to declare variables that cannot be reassigned, providing read-only references to values. In this case, totalPlayers, totalWins, addPlayerForm, and formMessage are declared as constants because they reference specific elements in the DOM that should not change throughout the execution of the script.
// variable that can be reassigned, meaning its value can be changed after it is assigned. It is used to declare variables that may need to be updated or modified during the execution of the script. In this case, totalLosses and totalKills are declared as let variables because they reference elements in the DOM that may need to be updated with new values as player data is loaded and displayed.







function loadPlayers() {    // Define a function called loadPlayers that fetches player data from the server and updates the UI accordingly
fetch("/database/players") // fetch is same as making a request  
    .then(response => {
        if (!response.ok) { // check if the response is not OK (status code not in the range 200-299)
            throw new Error("Failed to load players."); // throw an error in simple term is to stop the execution of the code and jump to the nearest catch block, allowing you to handle the error gracefully. In this case, if the response is not OK, an error is thrown with the message "Failed to load players.", which will be caught in the catch block below and logged to the console for debugging purposes.
        }

        return response.json(); // parse the response body as JSON and return it for further processing
    })
            
    .then(data => {
        console.log(data);
        loadMessage.textContent = ""; // display a success message when players are loaded
        loadMessage.className = ""; // clear any previous error message styling
        // we are clearing the error inside .then(data => { ... }) because if the fetch request is successful and the player data is loaded, we want to clear any previous error messages that may have been displayed. This ensures that the user sees a clean state without any lingering error messages when the data is successfully loaded.
        totalPlayers.textContent = data.length;
        const wins = data.reduce((sum, player) => sum + player.wins, 0); // data.reduce = combine elements into a single value, starting with 0, for each player, add their wins to the sum
        totalWins.textContent = wins;
        

        const playerTableBody = document.getElementById("player-table-body");
        
        const losses = data.reduce((sum, player) => sum + player.losses, 0);
        totalLosses.textContent = losses;

        const kills = data.reduce((sum, player) => sum + player.kills, 0);
        totalKills.textContent = kills;

        playerTableBody.textContent = ""; // clear the table body before populating it with new data
        data.forEach(player => { // for each player in the data array, create a new table row and populate it with the player's information
            const row = document.createElement("tr");
            const idCell = document.createElement("td");
            idCell.textContent = player.id;
            row.appendChild(idCell);
            const nameCell = document.createElement("td");  // create a new table cell for the player's name
            nameCell.textContent = player.name;
            row.appendChild(nameCell);
            const winsCell = document.createElement("td"); // sanething above but for wins
            winsCell.textContent = player.wins;
            row.appendChild(winsCell);
            const lossesCell = document.createElement("td"); // losses
            lossesCell.textContent = player.losses;
            row.appendChild(lossesCell);
            const killsCell = document.createElement("td"); // kills 
            killsCell.textContent = player.kills;
            row.appendChild(killsCell);
            
            // const addPlayerForm = document.getElementById("add-player-form"); // new table cell for the add player form

            const actionCell = document.createElement("td"); // create a new table cell for the action buttons

            const deleteButton = document.createElement("button"); // create a new button element for the delete action
            deleteButton.textContent = "Delete"; // set the text content of the delete button to "Delete"
            deleteButton.className = "delete-button";
            deleteButton.addEventListener("click", () => { // add a click event listener to the delete button
                deletePlayer(player.id); // call the deletePlayer function with the player's ID
            }); //addEventListener() simple  meaning: addEventListener() is a method that allows you to attach an event handler to a specific element, so that when a certain event occurs (like a click), the specified function will be executed. In this case, it is used to handle the click event on the delete button, allowing the code to log the ID of the player being deleted when the button is clicked.


            const editButton = document.createElement("button"); // create a new button element for the edit action
            editButton.textContent = "Edit"; // set the text content of the edit button to "Edit"
            editButton.className = "edit-button";
            editButton.addEventListener("click", () => { // add a click event listener to the edit button
                editPlayer(player); // call the editPlayer function with the player object
            });

            actionCell.appendChild(editButton); // append the edit button to the action cell
            //append in simple meaning: append means to add a new element as a child of an existing element. In this case, the edit button is added as a child of the action cell, allowing it to be displayed in the same row as the player's information in the table.




            //creating resuable function for deletePlayer() is a good idea because it allows you to encapsulate the logic for deleting a player in one place, making the code more organized and easier to maintain. By having a separate function, you can easily modify the deletion logic in the future without having to change multiple parts of the code. Additionally, it promotes code reusability, as you can call the deletePlayer() function from different parts of your application if needed.
            actionCell.appendChild(deleteButton); // append the delete button to the action cell
            row.appendChild(actionCell); // append the action cell to the row //append means to add a new element as a child of an existing element. In this case, the delete button is added as a child of the action cell, and the action cell is added as a child of the row. This allows the delete button to be displayed in the same row as the player's information in the table.
            // we are creating the delete button inside forEach loop because we want to create a delete button for each player in the data array. By creating the button inside the loop, we can associate it with the specific player it corresponds to, allowing us to delete that player when the button is clicked. If we created the button outside of the loop, it would not be associated with any specific player and would not function correctly.
            // we are using player.id instead of player.name in the console.log statement because the ID is a unique identifier for each player, while the name may not be unique. Using the ID ensures that we are referencing the correct player when logging the deletion action, even if multiple players have the same name. This helps to avoid confusion and ensures that the correct player is being deleted.

            playerTableBody.appendChild(row); // attaches the row to the table body
            // console.log(playerTableBody); // log the table body to the console . use it for temporary debugging purposes
        });
        filterPlayers(); // call the filterPlayers function to apply any existing search filters after loading the players
    })
    .catch(error => {
        console.error(error); // log any errors that occur during the fetch request to the console for debugging purposes

        // reason why we are displaying "N/A" for total players, wins, losses, and kills is because if there is an error during the fetch request, it means that the data is not available. Displaying "N/A" indicates to the user that the data is not available due to an error, rather than implying that there are zero players, wins, losses, or kills. This helps to avoid confusion and provides a clearer indication of the issue to the user.

        totalPlayers.textContent = "N/A"; // display "N/A" for total players if there is an error
        totalWins.textContent = "N/A"; // display "N/A" for total wins if there is an error
        totalLosses.textContent = "N/A"; // display "N/A" for total losses if there is an error
        totalKills.textContent = "N/A"; // display "N/A" for total kills if there is an error


        loadMessage.textContent = "Unable to load player data."; // display an error message to the user if there is an error during the fetch request
        loadMessage.className = "error-message"; // set the class of the load message to error-message for styling purposes
    }); // N/A: not available //N/A is more accurate then 0 because it indicates that the data is not available due to an error, rather than implying that there are zero players, wins, losses, or kills. This helps to avoid confusion and provides a clearer indication of the issue to the user.
}


function deletePlayer(playerId) { // Define a function called deletePlayer that takes a playerId as an argument and sends a DELETE request to the server to remove the player with that ID
    if(!confirm("Are you sure you want to delete this player?")) { // display a confirmation dialog to the user before deleting the player
        return; // if the user cancels the confirmation dialog, exit the function without deleting the player
    }

    fetch(`/database/players/${playerId}`, { // send a DELETE request to the server to remove the player with the specified ID
        method: "DELETE" // request method is DELETE
    })  
    .then(response => {
        if (!response.ok) { // check if the response is not OK (status code not in the range 200-299)
            throw new Error("Failed to delete player."); // throw an error if the response is not OK
        }

        loadPlayers(); // reload the players after deleting a player

        formMessage.textContent = "Player deleted successfully!"; // display a success message to the user
        formMessage.className = "success-message"; // set the class of the form message to success-message for styling purposes

    })
    .catch(error => { // catch any errors that occur during the fetch request
        console.error(error);

        formMessage.textContent = "Failed to delete player."; // display an error message to the user
        formMessage.className = "error-message"; // set the class of the form message to error-message for styling purposes
    });

    
}

//in simple meaning this function editplayer is used to populate the add player form with the information of the player that is being edited. It sets the editingPlayerId to the player's ID, indicating that we are editing this player. It then populates the input fields with the player's name, wins, losses, and kills. Finally, it changes the text of the submit button to "Update Player" to indicate that we are editing an existing player.
function editPlayer(player) { // Define a function called editPlayer that takes a player object as an argument and populates the add player form with the player's information for editing
    editingPlayerId = player.id; // set the editingPlayerId to the player's ID, indicating that we are editing this player

    document.getElementById("player-name").value = player.name; // populate the input field with the player's name
    document.getElementById("player-wins").value = player.wins; // populate the input field with the player's wins
    document.getElementById("player-losses").value = player.losses; // populate the input field with the player's losses
    document.getElementById("player-kills").value = player.kills; // populate the input field with the player's kills

    document.getElementById("add-player-form").querySelector("button").textContent = "Update Player"; // change the text of the submit button to "Update Player" to indicate that we are editing an existing player

    cancelEditButton.hidden = false; // show the cancel edit button when editing a player
}

function filterPlayers() { // Define a function called filterPlayers that filters the player table based on the search input value
    const searchTerm = playerSearch.value.toLowerCase().trim(); // get the value of the search input field and convert it to lowercase for case-insensitive comparison

    const rows = document.querySelectorAll("#player-table-body tr"); // get all the table rows in the player table body

    rows.forEach(row => { // for each row in the player table body, check if the player's name matches the search term
        const playerName = row.cells[1].textContent.toLowerCase(); // get the player's name from the second cell of the row and convert it to lowercase for case-insensitive comparison

        row.hidden = !playerName.includes(searchTerm); // hide the row if the player's name does not include the search term, otherwise show the row
    });
}

playerSearch.addEventListener("input", filterPlayers); // add an input event listener to the search input field that calls the filterPlayers function whenever the user types in the search field


function resetForm() { // Define a function called resetForm that resets the add player form and clears the editing state
    editingPlayerId = null; // reset the editingPlayerId to null, indicating that we are no longer editing a player
    addPlayerForm.reset(); // reset the add player form to clear all input fields
    addPlayerForm.querySelector("button").textContent = "Add Player"; // change the text of the submit button back to "Add Player" to indicate that we are adding a new player
    cancelEditButton.hidden = true; // hide the cancel edit button when not editing a player
}

cancelEditButton.addEventListener("click", () => { // add a click event listener to the cancel edit button that calls the resetForm function when clicked
    resetForm(); // call the resetForm function to reset the add player form and clear the editing state
    formMessage.textContent = ""; // clear any form submission messages when canceling the edit
    formMessage.className = ""; // clear any form submission message styling when canceling the edit
});


loadPlayers();

addPlayerForm.addEventListener("submit", event => { // add an event listener to the add player form that listens for the submit event
    event.preventDefault();

    const name = document.getElementById("player-name").value; // get the value of the input field with the ID "player-name" and assign it to the variable name
    const wins = parseInt(document.getElementById("player-wins").value); // same as above but for wins
    const losses = parseInt(document.getElementById("player-losses").value); // same as above but for losses
    const kills = parseInt(document.getElementById("player-kills").value); // same as above but for kills
    
    const newPlayer = { // create a new player object with the name, wins, losses, and kills
        name: name,
        wins: wins,
        losses: losses,
        kills: kills
    };

    console.log(JSON.stringify(newPlayer)); // log the new player object to the console for debugging purposes

    
    const isEditing = editingPlayerId !== null; // check if we are editing an existing player or adding a new player
    
    const url = isEditing // if we are editing an existing player, set the URL to the endpoint for updating that player, otherwise set it to the endpoint for adding a new player
        ? `/database/players/${editingPlayerId}`
        : "/database/players";

    fetch(url, {
        method: isEditing ? "PUT" : "POST", // set the request method to PUT if we are editing an existing player, or POST if we are adding a new player


        headers: { // set the headers of the request
            "Content-Type": "application/json" // set the content type to JSON
        },
        body: JSON.stringify(newPlayer) // set the body of the request to the new player object
    })
    .then(response => {
        console.log(response.status); // log the response status to the console for debugging purposes
        console.log(response.ok); // log the response ok status to the console for debugging purposes
        
        if (response.ok) { // if the response is OK, reload the players and reset the form
            loadPlayers(); // reload the players after adding or updating a player
            resetForm(); // reset the add player form after adding or updating a player

            formMessage.textContent = isEditing
                ? "Player updated successfully!"
                : "Player added successfully!";

            formMessage.className = "success-message";
        }

        else { // if the response is not OK, log an error message to the console
           console.error("Request failed:", response.status); // log an error message to the console if the request fails

            formMessage.textContent = isEditing
                ? "Failed to update player."
                : "Failed to add player.";
            formMessage.className = "error-message"; // set the class of the form message to error-message for styling purposes
        } //when JS executres formmessage.className = "error-message"; it will apply the CSS styles defined for the error-message class in the style.css file, which will change the appearance of the form message to indicate an error. This is useful for providing visual feedback to the user when an error occurs, such as when a player fails to be added to the database. The error message will be displayed in red color and bold font weight, making it stand out and easily noticeable to the user.
    })
    .catch(error => { // catch any errors that occur during the fetch request // .catch handles any errors that occur during the fetch request and logs them to the console for debugging purposes
        console.error(error); // log any errors that occur during the fetch request to the console for debugging purposes
        formMessage.textContent = "Unable to connect to the server."; // display an error message to the user
        formMessage.className = "error-message"; // this is for styling purposes, it sets the class of the form message to error-message so that it can be styled appropriately in the CSS
    
    
    });

});
// 422 meaning unprocessable entity, the server understands the content type of the request entity, and the syntax of the request entity is correct, but it was unable to process the contained instructions.
// 201 meaning created, the request has been fulfilled and has resulted in one or more new resources being created.
// 422 meaning validation error, the server understands the content type of the request entity, and the syntax of the request entity is correct, but it was unable to process the contained instructions.
// 500 meaning internal server error, the server encountered an unexpected condition that prevented it from fulfilling the request.
// 400 meaning bad request, the server cannot or will not process the request due to something that is perceived to be a client error (e.g., malformed request syntax, invalid request message framing, or deceptive request routing)