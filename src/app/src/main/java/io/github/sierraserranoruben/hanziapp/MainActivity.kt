package io.github.sierraserranoruben.hanziapp

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.padding
import androidx.compose.material3.Scaffold
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Modifier
import androidx.compose.ui.tooling.preview.Preview
import androidx.room.Room
import io.github.sierraserranoruben.hanziapp.data.AppDatabase
import io.github.sierraserranoruben.hanziapp.data.toEntity
import io.github.sierraserranoruben.hanziapp.domain.HanziCharacter
import io.github.sierraserranoruben.hanziapp.ui.theme.HanziAppTheme
import kotlinx.serialization.json.Json

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        val seedText = assets.open("characters_seed.json").bufferedReader().use { it.readText() }
        val characters = Json.decodeFromString<List<HanziCharacter>>(seedText)
        val database = Room.databaseBuilder(
            applicationContext,
            AppDatabase::class.java,
            "hanzi.db"
        ).build()
        val dao = database.characterDao()

        setContent {
            var message by remember { mutableStateOf(value = "...") }

            LaunchedEffect(key1 = Unit) {
                dao.upsertAll(characters = characters.map { it.toEntity() })
                val saved = dao.getAll()
                message = "${saved.size} ${saved[1].hanzi}"
            }

            HanziAppTheme {
                Scaffold(modifier = Modifier.fillMaxSize()) { innerPadding ->
                    Greeting(
                        name = message,
                        modifier = Modifier.padding(innerPadding)
                    )
                }
            }
        }
    }
}

@Composable
fun Greeting(name: String, modifier: Modifier = Modifier) {
    Text(
        text = "Hello $name!",
        modifier = modifier
    )
}

@Preview(showBackground = true)
@Composable
fun GreetingPreview() {
    HanziAppTheme {
        Greeting("Android")
    }
}