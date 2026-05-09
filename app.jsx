import React, { useState } from 'react'

function App(){
    const [status, setStatus] = useState("ready to clean?");

    const handleOrganize = async() => {
        setStatus("organize...");
        try {
            const response = await fetch('https://127.0.0.1:8000/organize',{
                method: 'POST',
            })
            const data = await response.json();
            setStatus(data.message);
        }
            catch (error) {
                setStatus("error connectiong to server");
        }

    };
}