import axiosInstance from "../../../services/api/axiosInstance";

export interface VectorResult {
    id: string;
    score: number;
    text: string;
}

export const getUsers = async (): Promise<VectorResult[]> => {
    const response = await axiosInstance.get<VectorResult[]>(
        "/vectors/search",
        {
            params: { q: "apple is a tech" }
        }
    );
    // console.log("API Response:", response);

    return response.data;
};