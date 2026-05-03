import React, { useEffect, useState } from "react";
import { getUsers, type VectorResult } from "./api/recruterApi";

function RecruterPage() {
    const [users, setUsers] = useState<VectorResult[]>([]);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState<string | null>(null);

    const fetchData = async () => {
        try {
            setLoading(true);
            const data = await getUsers();
            setUsers(data);
            setError(null);
        } catch (err) {
            setError("Failed to fetch users. Please try again later.");
            console.error(err);
        } finally {
            setLoading(false);
        }
    };

    useEffect(() => {
        fetchData();
    }, []);

    useEffect(() => {
        console.log("Fetched users:", users);
    },[users])
    return (
        <div>RecruterPage</div>
    )
}

export default RecruterPage