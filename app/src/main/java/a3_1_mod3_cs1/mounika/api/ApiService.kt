package a3_1_mod3_cs1.mounika.api

import a3_1_mod3_cs1.mounika.api.models.Answer
import a3_1_mod3_cs1.mounika.api.models.Question
import okhttp3.MultipartBody
import retrofit2.Call
import retrofit2.http.*

interface ApiService {
    @GET("health")
    fun healthCheck(): Call<HashMap<String, String>>

    @Multipart
    @POST("upload")
    fun uploadDocument(
        @Part file: MultipartBody.Part
    ): Call<HashMap<String, Any>>

    @POST("ask")
    fun askQuestion(
        @Body question: Question
    ): Call<Answer>

    @POST("clear")
    fun clearDocuments(): Call<HashMap<String, String>>
}